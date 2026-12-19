import {
  Category,
  Role,
  Company,
  QuestionDetail,
  QuestionSummary,
  PaginatedResponse,
  SitemapData,
  CandidateProgressItem,
} from './types';
import {
  MOCK_CATEGORIES,
  MOCK_ROLES,
  MOCK_COMPANIES,
  MOCK_QUESTIONS,
} from './mockData';

const ENV_API_URL = import.meta.env.VITE_API_BASE_URL;
const BASE_URL =
  ENV_API_URL && !ENV_API_URL.includes('127.0.0.1') && !ENV_API_URL.includes('localhost')
    ? ENV_API_URL
    : typeof window !== 'undefined'
    ? '/api'
    : 'http://127.0.0.1:8000/api';
const DEFAULT_TIMEOUT_MS = 8000;

let cachedCategories: Category[] | null = null;
let cachedRoles: Role[] | null = null;
let cachedCompanies: Company[] | null = null;

export function hasDpdpAnalyticsConsent(): boolean {
  if (typeof window === 'undefined') return false;
  return localStorage.getItem('cx_dpdp_consent') === 'accepted';
}

export function getUserKey(): string {
  if (typeof window === 'undefined') return 'anon-ssg';
  const existing = localStorage.getItem('cx_candidate_key');
  if (existing) return existing;
  const generated = `cx-${Math.random().toString(36).slice(2, 10)}-${Date.now().toString(36)}`;
  localStorage.setItem('cx_candidate_key', generated);
  return generated;
}

async function fetchJson<T>(endpoint: string, options?: RequestInit): Promise<T> {
  const url = `${BASE_URL.replace(/\/$/, '')}/${endpoint.replace(/^\//, '')}`;
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), DEFAULT_TIMEOUT_MS);

  try {
    const response = await fetch(url, {
      signal: controller.signal,
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
      },
      ...options,
    });

    if (!response.ok) {
      throw new Error(`API error ${response.status}: ${response.statusText}`);
    }

    return await response.json();
  } finally {
    clearTimeout(timeoutId);
  }
}

export const api = {
  async getCategories(): Promise<Category[]> {
    if (cachedCategories) return cachedCategories;
    try {
      const data = await fetchJson<Category[]>('categories/');
      cachedCategories = data;
      return data;
    } catch (e) {
      console.warn('API fallback to mock categories:', e);
      return MOCK_CATEGORIES;
    }
  },

  async getRoles(): Promise<Role[]> {
    if (cachedRoles) return cachedRoles;
    try {
      const data = await fetchJson<Role[]>('roles/');
      cachedRoles = data;
      return data;
    } catch (e) {
      console.warn('API fallback to mock roles:', e);
      return MOCK_ROLES;
    }
  },

  async getCompanies(industry?: string): Promise<Company[]> {
    if (!industry && cachedCompanies) return cachedCompanies;
    try {
      const endpoint = industry ? `companies/?industry=${encodeURIComponent(industry)}` : 'companies/';
      const data = await fetchJson<Company[]>(endpoint);
      if (!industry) cachedCompanies = data;
      return data;
    } catch (e) {
      console.warn('API fallback to mock companies:', e);
      return MOCK_COMPANIES;
    }
  },

  async getCompanyDetail(slug: string): Promise<Company> {
    const cleanSlug = encodeURIComponent(slug.trim());
    try {
      return await fetchJson<Company>(`companies/${cleanSlug}/`);
    } catch (e) {
      const found = MOCK_COMPANIES.find((c) => c.slug === slug);
      if (found) return found;
      throw e;
    }
  },

  async getQuestions(params?: {
    category?: string;
    role?: string;
    company?: string;
    industry?: string;
    interview_round?: string;
    difficulty?: string;
    experience_level?: string;
    search?: string;
    featured?: boolean;
    is_common?: boolean;
    is_star_method?: boolean;
    page?: number;
  }): Promise<PaginatedResponse<QuestionSummary>> {
    try {
      const query = new URLSearchParams();
      if (params?.category) query.set('category', params.category.trim());
      if (params?.role) query.set('role', params.role.trim());
      if (params?.company) query.set('company', params.company.trim());
      if (params?.industry) query.set('industry', params.industry.trim());
      if (params?.interview_round) query.set('interview_round', params.interview_round.trim());
      if (params?.difficulty) query.set('difficulty', params.difficulty.trim());
      if (params?.experience_level) query.set('experience_level', params.experience_level.trim());
      if (params?.search) query.set('search', params.search.trim().slice(0, 100));
      if (params?.featured !== undefined) query.set('featured', String(params.featured));
      if (params?.is_common !== undefined) query.set('is_common', String(params.is_common));
      if (params?.is_star_method !== undefined) query.set('is_star_method', String(params.is_star_method));
      if (params?.page) query.set('page', String(Math.max(1, params.page)));

      return await fetchJson<PaginatedResponse<QuestionSummary>>(`questions/?${query.toString()}`);
    } catch (e) {
      console.warn('API fallback to mock questions:', e);
      const results: QuestionSummary[] = MOCK_QUESTIONS.map((q) => ({
        id: q.id,
        text: q.text,
        slug: q.slug,
        category: q.category,
        role_name: q.role_name,
        role_slug: q.role_slug,
        company_name: q.company?.name || null,
        company_slug: q.company?.slug || null,
        is_common: q.is_common,
        candidate_reported_label: q.candidate_reported_label,
        is_star_method: q.is_star_method,
        is_featured: q.is_featured,
        available_profiles: q.answer_versions.map((v) => v.profile),
        created_at: q.created_at,
      }));
      return { count: results.length, next: null, previous: null, results };
    }
  },

  async getQuestionDetail(slug: string): Promise<QuestionDetail> {
    const cleanSlug = encodeURIComponent(slug.trim());
    try {
      return await fetchJson<QuestionDetail>(`questions/${cleanSlug}/`);
    } catch (e) {
      const found = MOCK_QUESTIONS.find((q) => q.slug === slug);
      if (found) return found;
      throw new Error(`Question not found for slug: ${slug}`);
    }
  },

  async getMockQuestions(params: {
    round?: string;
    company?: string;
    role?: string;
    difficulty?: string;
    limit?: number;
  }): Promise<{ count: number; questions: QuestionDetail[] }> {
    const query = new URLSearchParams();
    if (params.round) query.set('round', params.round);
    if (params.company) query.set('company', params.company);
    if (params.role) query.set('role', params.role);
    if (params.difficulty) query.set('difficulty', params.difficulty);
    if (params.limit) query.set('limit', String(params.limit));
    return await fetchJson<{ count: number; questions: QuestionDetail[] }>(`questions/mock/?${query.toString()}`);
  },

  async getProgress(): Promise<{
    items: CandidateProgressItem[];
    summary: { learned: number; bookmarked: number; practiced: number };
  }> {
    const userKey = getUserKey();
    try {
      return await fetchJson(`analytics/progress/?user_key=${encodeURIComponent(userKey)}`);
    } catch {
      return { items: [], summary: { learned: 0, bookmarked: 0, practiced: 0 } };
    }
  },

  async saveProgress(payload: {
    question_id: number;
    is_learned?: boolean;
    is_bookmarked?: boolean;
    increment_attempt?: boolean;
    mock_score?: number;
    confidence_rating?: number;
  }): Promise<CandidateProgressItem | null> {
    try {
      return await fetchJson<CandidateProgressItem>('analytics/progress/', {
        method: 'POST',
        body: JSON.stringify({
          user_key: getUserKey(),
          ...payload,
        }),
      });
    } catch (e) {
      console.debug('Progress save skipped:', e);
      return null;
    }
  },

  async eraseProgress(): Promise<{ status: string; deleted_records: number }> {
    const userKey = getUserKey();
    try {
      const res = await fetchJson<{ status: string; deleted_records: number }>(
        `analytics/progress/?user_key=${encodeURIComponent(userKey)}`,
        { method: 'DELETE' }
      );
      if (typeof window !== 'undefined') {
        localStorage.removeItem('cx_candidate_key');
        localStorage.removeItem('cx_dpdp_consent');
      }
      return res;
    } catch {
      if (typeof window !== 'undefined') {
        localStorage.removeItem('cx_candidate_key');
        localStorage.removeItem('cx_dpdp_consent');
      }
      return { status: 'erased_local', deleted_records: 0 };
    }
  },

  async getSitemapData(): Promise<SitemapData> {
    try {
      return await fetchJson<SitemapData>('sitemap/');
    } catch {
      return {
        questions: MOCK_QUESTIONS.map((q) => ({ slug: q.slug, updated_at: q.updated_at })),
        categories: MOCK_CATEGORIES.map((c) => c.slug),
        roles: MOCK_ROLES.map((r) => r.slug),
        companies: MOCK_COMPANIES.map((c) => c.slug),
      };
    }
  },

  async trackSearch(query: string, resultsCount: number = 0): Promise<void> {
    if (!hasDpdpAnalyticsConsent()) return;
    const cleanQuery = query.trim().slice(0, 200);
    if (!cleanQuery || cleanQuery.length < 2) return;
    try {
      await fetchJson('analytics/search/', {
        method: 'POST',
        body: JSON.stringify({ query: cleanQuery, results_count: resultsCount }),
      });
    } catch (e) {
      console.debug('Search logging skipped:', e);
    }
  },

  clearCache(): void {
    cachedCategories = null;
    cachedRoles = null;
    cachedCompanies = null;
  },
};
