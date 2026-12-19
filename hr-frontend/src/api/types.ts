export type AnswerProfileType =
  | 'fresher'
  | 'experienced'
  | 'technical'
  | 'simple'
  | 'professional'
  | 'internship';

export interface Category {
  id: number;
  name: string;
  slug: string;
  description: string;
  order: number;
  question_count?: number;
}

export interface Role {
  id: number;
  name: string;
  slug: string;
  industry?: string;
  description: string;
  required_skills?: string[];
  experience_level?: string;
  technical_competencies?: string[];
  order: number;
  question_count?: number;
}

export interface PrepResource {
  title: string;
  url: string;
  type: string;
}

export interface Company {
  id: number;
  name: string;
  slug: string;
  company_type_name?: string;
  company_type_slug?: string;
  industry?: string;
  logo_url?: string;
  website?: string;
  careers_url?: string;
  description: string;
  business_model?: string;
  products_services?: string[];
  major_technologies?: string[];
  company_values?: string[];
  work_culture?: string;
  interview_stages?: string[];
  aptitude_pattern?: string;
  questions_to_ask?: string[];
  prep_resources?: PrepResource[];
  last_verified?: string;
  question_count?: number;
}

export interface ResourceSource {
  id: number;
  source_name: string;
  source_url: string;
  source_type: string;
  source_type_label: string;
  reliability_classification: string;
  reliability_label: string;
  access_date: string;
}

export interface MappedEntity {
  name: string;
  slug: string;
}

export interface AnswerVersion {
  id: number;
  profile: AnswerProfileType;
  profile_label: string;
  sample_response: string;
  situation?: string;
  task?: string;
  action?: string;
  result?: string;
  key_points: string[];
  keywords?: string[];
  why_it_works: string;
  common_mistakes: string[];
  personalization_tips: string;
  speaking_guidance?: string;
  faster_approach?: string;
  follow_up_questions?: string[];
  updated_at: string;
}

export interface RelatedQuestion {
  id: number;
  text: string;
  slug: string;
  category_name: string;
  company_name: string | null;
  interview_round?: string;
  difficulty?: string;
  is_star_method: boolean;
  candidate_reported_label: string;
}

export interface QuestionSummary {
  id: number;
  text: string;
  slug: string;
  category: Category;
  subcategory?: string;
  interview_round?: string;
  difficulty?: string;
  question_type?: string;
  experience_level?: string;
  role_name: string | null;
  role_slug: string | null;
  company_name: string | null;
  company_slug: string | null;
  is_common: boolean;
  candidate_reported_label: string;
  mapped_companies_count?: number;
  mapped_companies?: MappedEntity[];
  is_star_method: boolean;
  is_featured: boolean;
  available_profiles: AnswerProfileType[];
  last_verified?: string;
  created_at: string;
}

export interface QuestionDetail {
  id: number;
  text: string;
  slug: string;
  category: Category;
  subcategory?: string;
  interview_round?: string;
  difficulty?: string;
  question_type?: string;
  experience_level?: string;
  role_name: string | null;
  role_slug: string | null;
  company: Company | null;
  is_common: boolean;
  candidate_reported_label: string;
  mapped_companies?: MappedEntity[];
  mapped_roles?: MappedEntity[];
  sources?: ResourceSource[];
  is_star_method: boolean;
  is_featured: boolean;
  answer_versions: AnswerVersion[];
  related_questions: RelatedQuestion[];
  last_verified?: string;
  created_at: string;
  updated_at: string;
}

export interface CandidateProgressItem {
  id: number;
  user_key: string;
  question: number;
  question_slug: string;
  question_text: string;
  interview_round: string;
  is_learned: boolean;
  is_bookmarked: boolean;
  practice_attempts: number;
  mock_score: number | null;
  confidence_rating: number;
  updated_at: string;
}

export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

export interface SitemapData {
  questions: { slug: string; updated_at: string }[];
  categories: string[];
  roles: string[];
  companies: string[];
}
