import React, { useState, useEffect, useMemo } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import {
  Sparkles,
  ArrowRight,
  Briefcase,
  Building2,
  GraduationCap,
  Layers,
  ChevronRight,
  Mic,
  Timer,
  BarChart3,
  BookOpen,
  X,
} from 'lucide-react';
import { api } from '../api/client';
import { Category, Role, QuestionSummary } from '../api/types';
import { SearchBar } from '../components/common/SearchBar';
import { ReportedByCandidatesBadge, StarBadge, CommonQuestionBadge } from '../components/common/Badge';
import { SeoMeta } from '../components/seo/SeoMeta';

const INTERVIEW_STAGES: {
  id: string;
  label: string;
  subtitle: string;
  slugs: string[];
  accent: string;
}[] = [
  {
    id: 'round-1',
    label: 'Round 1 · Screening',
    subtitle: 'First impression, aptitude & thinking speed',
    slugs: [
      'introductions',
      'aptitude-reasoning',
      'puzzles-analytical-riddles',
      'personal-background',
    ],
    accent: 'text-emerald-700 bg-emerald-50 border-emerald-200',
  },
  {
    id: 'round-2',
    label: 'Round 2 · Core & Technical',
    subtitle: 'Fundamentals, problem solving & engineering judgment',
    slugs: ['technical-problem-solving', 'critical-engineering-judgment'],
    accent: 'text-blue-700 bg-blue-50 border-blue-200',
  },
  {
    id: 'round-3',
    label: 'Round 3 · Behavioral & Final HR',
    subtitle: 'Teamwork, conflict, goals & situational decisions',
    slugs: [
      'behavioral-teamwork',
      'conflict-failure',
      'situational-judgment',
      'career-goals-fit',
      'work-ethic-relocation',
    ],
    accent: 'text-purple-700 bg-purple-50 border-purple-200',
  },
];

export const HomePage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const [categories, setCategories] = useState<Category[]>([]);
  const [roles, setRoles] = useState<Role[]>([]);
  const [questions, setQuestions] = useState<QuestionSummary[]>([]);
  const [totalCount, setTotalCount] = useState(0);
  const [loading, setLoading] = useState(true);

  const selectedCategory = searchParams.get('category') || '';
  const selectedRole = searchParams.get('role') || '';
  const selectedCompany = searchParams.get('company') || '';
  const selectedRound = searchParams.get('round') || '';
  const selectedDifficulty = searchParams.get('difficulty') || '';
  const currentPage = Math.max(1, parseInt(searchParams.get('page') || '1', 10) || 1);

  useEffect(() => {
    async function loadTaxonomies() {
      try {
        const [catData, roleData] = await Promise.all([
          api.getCategories(),
          api.getRoles(),
        ]);
        setCategories(catData);
        setRoles(roleData);
      } catch (e) {
        console.error('Failed to load taxonomies:', e);
      }
    }
    loadTaxonomies();
  }, []);

  useEffect(() => {
    async function loadQuestions() {
      setLoading(true);
      try {
        const res = await api.getQuestions({
          category: selectedCategory || undefined,
          role: selectedRole || undefined,
          company: selectedCompany || undefined,
          interview_round: selectedRound || undefined,
          difficulty: selectedDifficulty || undefined,
          page: currentPage,
        });
        setQuestions(res.results);
        setTotalCount(res.count);
      } catch (e) {
        console.error('Failed to load questions:', e);
      } finally {
        setLoading(false);
      }
    }
    loadQuestions();
  }, [selectedCategory, selectedRole, selectedCompany, selectedRound, selectedDifficulty, currentPage]);

  const scrollToSection = (id: string) => {
    setTimeout(() => {
      document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 60);
  };

  const setFilter = (key: string, value: string, shouldScroll: boolean = false) => {
    const next = new URLSearchParams(searchParams);
    if (value) {
      next.set(key, value);
    } else {
      next.delete(key);
    }
    if (key !== 'page') {
      next.delete('page');
    }
    setSearchParams(next);
    if (shouldScroll && value) {
      scrollToSection('questions-section');
    }
  };

  const groupedCategories = useMemo(() => {
    const bySlug = new Map(categories.map((c) => [c.slug, c]));
    const used = new Set<string>();

    const groups = INTERVIEW_STAGES.map((stage) => {
      const items = stage.slugs
        .map((slug) => bySlug.get(slug))
        .filter((c): c is Category => Boolean(c));
      items.forEach((c) => used.add(c.slug));
      return { ...stage, items };
    }).filter((g) => g.items.length > 0);

    const remaining = categories.filter((c) => !used.has(c.slug));
    if (remaining.length > 0) {
      groups.push({
        id: 'more',
        label: 'More Topics',
        subtitle: 'Additional practice categories',
        slugs: remaining.map((c) => c.slug),
        accent: 'text-slate-700 bg-slate-100 border-slate-200',
        items: remaining,
      });
    }
    return groups;
  }, [categories]);

  const activeCategoryObj = categories.find(
    (c) => c.slug.toLowerCase() === selectedCategory.toLowerCase()
  );
  const activeRoleObj = roles.find(
    (r) => r.slug.toLowerCase() === selectedRole.toLowerCase()
  );
  const hasFilters = Boolean(selectedCategory || selectedRole || selectedCompany);

  const featuredRoles = roles.slice(0, 5);

  return (
    <div className="space-y-14 pb-16 animate-fade-in">
      <SeoMeta
        title="Prepare Smart. Speak Confidently. Get Hired"
        description="Free interview preparation portal for students and professionals. Simple, natural spoken answers across 6 profiles: Fresher, Experienced, Technical, Simple English, Professional, and Internship."
      />

      {/* 1. Focused Hero Section */}
      <section className="relative overflow-hidden pt-12 pb-14 md:pt-16 md:pb-18 bg-gradient-to-b from-brand-purple-light/70 via-white to-slate-50 border-b border-brand-purple-border">
        <div className="absolute inset-0 bg-cx-grid pointer-events-none" />
        <div className="relative z-10 max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center space-y-6 animate-slide-up">
          <div className="flex justify-center">
            <img
              src="/logo.png"
              alt="CodexPetra Official Logo"
              className="h-14 sm:h-16 w-auto object-contain rounded-2xl shadow-sm border border-brand-purple-border/60 bg-white p-1"
            />
          </div>

          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider bg-brand-purple-light text-brand-purple border border-brand-purple-border">
            <Sparkles className="w-3.5 h-3.5 text-brand-purple" />
            <span>CodexPetra Interview Prep • 100% Free</span>
          </div>

          <h1 className="text-3xl sm:text-5xl font-extrabold text-brand-navy tracking-tight leading-tight">
            Prepare Smart. Speak Confidently.{' '}
            <span className="text-cx-hero-gradient">Get Hired.</span>
          </h1>

          <p className="max-w-2xl mx-auto text-base sm:text-lg text-slate-600 leading-relaxed">
            Simple, human answers across <strong>6 profiles</strong> — Fresher, Experienced, Technical, Simple English, Professional &amp; Internship — with guidance on how to actually say them.
          </p>

          <div className="max-w-2xl mx-auto pt-1">
            <SearchBar placeholder="Search 'Tell me about yourself', '12 coins puzzle', or a topic..." />
          </div>

          {/* Primary & Secondary CTAs */}
          <div className="flex flex-wrap items-center justify-center gap-3 pt-2">
            <button
              onClick={() => scrollToSection('start-path')}
              className="inline-flex items-center gap-2 px-6 py-3 rounded-xl text-sm font-bold bg-brand-purple text-white hover:bg-brand-purple/90 shadow-md hover:-translate-y-0.5 transition-all"
            >
              <span>Start Practicing</span>
              <ArrowRight className="w-4 h-4" />
            </button>
            <Link
              to="/mock-interview"
              className="inline-flex items-center gap-2 px-6 py-3 rounded-xl text-sm font-bold bg-white text-brand-navy border border-brand-purple-border hover:border-brand-purple/60 hover:-translate-y-0.5 transition-all shadow-sm"
            >
              <Timer className="w-4 h-4 text-brand-purple" />
              <span>Take a Mock Interview</span>
            </Link>
          </div>
        </div>
      </section>

      {/* 2. Step 1: Choose Your Starting Point */}
      <section
        id="start-path"
        className="scroll-mt-20 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-5"
      >
        <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-2">
          <div>
            <span className="text-[11px] font-bold uppercase tracking-wider text-brand-purple">
              Step 1 of 3
            </span>
            <h2 className="text-xl sm:text-2xl font-extrabold text-brand-navy">
              Choose Your Starting Point
            </h2>
          </div>
          <p className="text-xs sm:text-sm text-slate-500">
            Pick the track that matches your interview right now.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <button
            onClick={() => setFilter('category', 'introductions', true)}
            className="group text-left bg-white rounded-2xl border border-brand-purple-border hover:border-emerald-400 p-6 shadow-sm hover:-translate-y-0.5 hover:shadow-lg transition-all space-y-3"
          >
            <div className="w-10 h-10 rounded-xl bg-emerald-50 border border-emerald-200 flex items-center justify-center">
              <GraduationCap className="w-5 h-5 text-emerald-700" />
            </div>
            <h3 className="text-base font-bold text-brand-navy group-hover:text-emerald-700 transition-colors">
              Fresher &amp; Campus Placements
            </h3>
            <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
              Start with introductions, aptitude, puzzles, and core basics asked in first-round drives.
            </p>
            <div className="inline-flex items-center gap-1 text-xs font-bold text-emerald-700 pt-1">
              <span>Start with Basics</span>
              <ChevronRight className="w-3.5 h-3.5 group-hover:translate-x-0.5 transition-transform" />
            </div>
          </button>

          <button
            onClick={() => setFilter('category', 'conflict-failure', true)}
            className="group text-left bg-white rounded-2xl border border-brand-purple-border hover:border-indigo-400 p-6 shadow-sm hover:-translate-y-0.5 hover:shadow-lg transition-all space-y-3"
          >
            <div className="w-10 h-10 rounded-xl bg-indigo-50 border border-indigo-200 flex items-center justify-center">
              <Briefcase className="w-5 h-5 text-indigo-700" />
            </div>
            <h3 className="text-base font-bold text-brand-navy group-hover:text-indigo-700 transition-colors">
              Experienced Job Switch
            </h3>
            <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
              Focus on conflict, ownership, failure stories, and real-world engineering trade-offs.
            </p>
            <div className="inline-flex items-center gap-1 text-xs font-bold text-indigo-700 pt-1">
              <span>Practice Conflict &amp; STAR</span>
              <ChevronRight className="w-3.5 h-3.5 group-hover:translate-x-0.5 transition-transform" />
            </div>
          </button>

          <Link
            to="/companies"
            className="group text-left bg-white rounded-2xl border border-brand-purple-border hover:border-brand-purple/60 p-6 shadow-sm hover:-translate-y-0.5 hover:shadow-lg transition-all space-y-3"
          >
            <div className="w-10 h-10 rounded-xl bg-brand-purple-light border border-brand-purple-border flex items-center justify-center">
              <Building2 className="w-5 h-5 text-brand-purple" />
            </div>
            <h3 className="text-base font-bold text-brand-navy group-hover:text-brand-purple transition-colors">
              Prepare by Company
            </h3>
            <p className="text-xs sm:text-sm text-slate-600 leading-relaxed">
              Explore 59 companies across 8 industries with hiring stages, values, and mapped questions.
            </p>
            <div className="inline-flex items-center gap-1 text-xs font-bold text-brand-purple pt-1">
              <span>Browse 59 Companies</span>
              <ChevronRight className="w-3.5 h-3.5 group-hover:translate-x-0.5 transition-transform" />
            </div>
          </Link>
        </div>
      </section>

      {/* 3. Step 2: Browse by Real Interview Stage */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-6">
        <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-2">
          <div>
            <span className="text-[11px] font-bold uppercase tracking-wider text-brand-purple">
              Step 2 of 3
            </span>
            <h2 className="text-xl sm:text-2xl font-extrabold text-brand-navy flex items-center gap-2">
              <Layers className="w-5 h-5 text-brand-purple" />
              <span>Follow the Real Interview Order</span>
            </h2>
          </div>
          {selectedCategory && (
            <button
              onClick={() => setFilter('category', '')}
              className="text-xs text-brand-purple hover:underline font-semibold self-start sm:self-auto"
            >
              Clear Category Filter
            </button>
          )}
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-5">
          {groupedCategories.map((stage) => (
            <div
              key={stage.id}
              className="bg-white rounded-2xl border border-brand-purple-border p-5 shadow-sm flex flex-col gap-3"
            >
              <div className="space-y-1 pb-2 border-b border-slate-100">
                <span
                  className={`inline-block px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${stage.accent}`}
                >
                  {stage.label}
                </span>
                <p className="text-xs text-slate-500">{stage.subtitle}</p>
              </div>

              <div className="space-y-2">
                {stage.items.map((cat) => {
                  const isSelected = selectedCategory.toLowerCase() === cat.slug.toLowerCase();
                  return (
                    <button
                      key={cat.id}
                      onClick={() => setFilter('category', isSelected ? '' : cat.slug, !isSelected)}
                      className={`w-full px-3.5 py-2.5 rounded-xl border text-left transition-all flex items-center justify-between gap-2 ${
                        isSelected
                          ? 'bg-brand-purple-light border-brand-purple text-brand-purple font-bold shadow-xs'
                          : 'bg-slate-50/70 border-slate-200/80 hover:border-brand-purple/50 hover:bg-white text-slate-800'
                      }`}
                    >
                      <span className="text-xs font-semibold truncate">{cat.name}</span>
                      <span className="text-[11px] text-slate-500 whitespace-nowrap flex items-center gap-1">
                        <span>{cat.question_count || 0}</span>
                        <ChevronRight className="w-3 h-3 text-slate-400" />
                      </span>
                    </button>
                  );
                })}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* 4. Step 3: Filter by Department & Practice Questions */}
      <section
        id="questions-section"
        className="scroll-mt-20 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-5"
      >
        <div className="flex flex-col gap-4 pb-4 border-b border-slate-200">
          <div className="flex flex-wrap items-end justify-between gap-3">
            <div>
              <span className="text-[11px] font-bold uppercase tracking-wider text-brand-purple">
                Step 3 of 3
              </span>
              <div className="flex items-center gap-2.5 mt-0.5">
                <h2 className="text-xl sm:text-2xl font-extrabold text-brand-navy">
                  Practice Questions
                </h2>
                <span className="px-2.5 py-0.5 rounded-full text-xs font-bold bg-brand-purple-light text-brand-purple">
                  {totalCount}
                </span>
              </div>
            </div>

            {/* Clean Department / Role Dropdown */}
            <div className="flex items-center gap-2">
              <label
                htmlFor="role-select"
                className="text-xs font-semibold text-slate-500 hidden sm:inline"
              >
                Department / Role:
              </label>
              <select
                id="role-select"
                value={selectedRole}
                onChange={(e) => setFilter('role', e.target.value, false)}
                className="px-3.5 py-2 rounded-xl text-xs font-semibold bg-white text-slate-800 border border-slate-300 hover:border-brand-purple/60 focus:outline-none focus:ring-2 focus:ring-brand-purple/30"
              >
                <option value="">All Roles &amp; Departments ({roles.length})</option>
                {roles.map((r) => (
                  <option key={r.id} value={r.slug}>
                    {r.name}
                  </option>
                ))}
              </select>
            </div>
          </div>

          {/* Quick Role Chips (only top 5 so it stays clean) + Active Filter Chips */}
          <div className="flex flex-wrap items-center gap-2">
            <button
              onClick={() => setFilter('role', '', false)}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold border transition-all ${
                !selectedRole
                  ? 'bg-brand-navy text-white border-brand-navy'
                  : 'bg-white text-slate-600 border-slate-200 hover:border-brand-purple/50'
              }`}
            >
              All Roles
            </button>
            {featuredRoles.map((r) => {
              const isSelected = selectedRole.toLowerCase() === r.slug.toLowerCase();
              return (
                <button
                  key={r.id}
                  onClick={() => setFilter('role', isSelected ? '' : r.slug, false)}
                  className={`px-3 py-1.5 rounded-lg text-xs font-semibold border transition-all ${
                    isSelected
                      ? 'bg-brand-purple text-white border-brand-purple'
                      : 'bg-white text-slate-600 border-slate-200 hover:border-brand-purple/50'
                  }`}
                >
                  {r.name}
                </button>
              );
            })}

            {hasFilters && (
              <div className="flex flex-wrap items-center gap-1.5 ml-auto">
                {activeCategoryObj && (
                  <button
                    onClick={() => setFilter('category', '')}
                    className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[11px] font-bold bg-brand-purple-light text-brand-purple border border-brand-purple-border"
                  >
                    <span>{activeCategoryObj.name}</span>
                    <X className="w-3 h-3" />
                  </button>
                )}
                {activeRoleObj && (
                  <button
                    onClick={() => setFilter('role', '')}
                    className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[11px] font-bold bg-indigo-50 text-indigo-700 border border-indigo-200"
                  >
                    <span>{activeRoleObj.name}</span>
                    <X className="w-3 h-3" />
                  </button>
                )}
                <button
                  onClick={() => setSearchParams(new URLSearchParams())}
                  className="text-xs font-semibold text-rose-600 hover:underline px-2"
                >
                  Reset All
                </button>
              </div>
            )}
          </div>
        </div>

        {loading ? (
          <div className="p-12 text-center text-slate-400">Loading questions...</div>
        ) : questions.length === 0 ? (
          <div className="bg-white rounded-3xl border border-dashed border-slate-300 p-12 text-center space-y-3">
            <p className="text-base font-semibold text-slate-700">No questions match these filters</p>
            <p className="text-xs text-slate-500">Try clearing the role or category filter above.</p>
          </div>
        ) : (
          <>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {questions.map((q) => (
                <Link
                  key={q.id}
                  to={`/questions/${q.slug}`}
                  className="group bg-white rounded-2xl border border-brand-purple-border hover:border-brand-purple/60 p-5 shadow-sm hover:-translate-y-0.5 hover:shadow-lg transition-all duration-200 flex flex-col justify-between gap-4"
                >
                  <div className="space-y-2.5">
                    <div className="flex flex-wrap items-center gap-1.5">
                      <span className="px-2.5 py-0.5 rounded-md text-[11px] font-semibold bg-slate-100 text-slate-700">
                        {q.category.name}
                      </span>

                      {q.mapped_companies_count && q.mapped_companies_count > 1 ? (
                        <span className="px-2.5 py-0.5 rounded-md text-[11px] font-bold bg-indigo-50 text-indigo-700 border border-indigo-200">
                          {q.mapped_companies_count} companies
                        </span>
                      ) : q.is_common ? (
                        <CommonQuestionBadge />
                      ) : (
                        <ReportedByCandidatesBadge companyName={q.company_name || undefined} />
                      )}

                      {q.is_star_method && <StarBadge />}
                    </div>

                    <h3 className="text-base font-bold text-slate-900 group-hover:text-brand-purple transition-colors leading-snug">
                      {q.text}
                    </h3>
                  </div>

                  <div className="pt-2.5 border-t border-slate-100 flex items-center justify-end">
                    <span className="inline-flex items-center gap-1 text-xs font-bold text-brand-purple group-hover:translate-x-0.5 transition-transform">
                      <span>Practice Answer</span>
                      <ArrowRight className="w-3.5 h-3.5" />
                    </span>
                  </div>
                </Link>
              ))}
            </div>

            {totalCount > 20 && (
              <div className="flex items-center justify-between pt-6 mt-4 border-t border-slate-200">
                <button
                  disabled={currentPage <= 1}
                  onClick={() => {
                    setFilter('page', currentPage > 2 ? String(currentPage - 1) : '');
                    scrollToSection('questions-section');
                  }}
                  className="px-4 py-2 rounded-xl text-xs font-bold border border-slate-200 bg-white text-slate-700 hover:border-brand-purple disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
                >
                  ← Previous
                </button>
                <span className="text-xs font-semibold text-slate-500">
                  Page {currentPage} of {Math.ceil(totalCount / 20)}
                </span>
                <button
                  disabled={currentPage >= Math.ceil(totalCount / 20)}
                  onClick={() => {
                    setFilter('page', String(currentPage + 1));
                    scrollToSection('questions-section');
                  }}
                  className="px-4 py-2 rounded-xl text-xs font-bold border border-slate-200 bg-white text-slate-700 hover:border-brand-purple disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
                >
                  Next →
                </button>
              </div>
            )}
          </>
        )}
      </section>

      {/* 5. Guided Next Steps Strip */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-3xl border border-brand-purple-border p-6 sm:p-8 shadow-sm space-y-5">
          <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-2">
            <div>
              <span className="text-[11px] font-bold uppercase tracking-wider text-brand-purple">
                Keep Going
              </span>
              <h2 className="text-lg sm:text-xl font-extrabold text-brand-navy">
                Turn Reading Into Real Confidence
              </h2>
            </div>
            <p className="text-xs text-slate-500">
              Three quick tools to finish your prep.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <Link
              to="/academy"
              className="group p-5 rounded-2xl bg-slate-50/80 border border-slate-200 hover:border-brand-purple/60 hover:bg-white transition-all space-y-2"
            >
              <div className="flex items-center gap-2 text-brand-purple">
                <BookOpen className="w-4 h-4" />
                <span className="text-xs font-bold uppercase tracking-wider">01 · Learn</span>
              </div>
              <h3 className="text-sm font-bold text-brand-navy group-hover:text-brand-purple">
                Communication Academy
              </h3>
              <p className="text-xs text-slate-600 leading-relaxed">
                Simple STAR, PREP &amp; Think-Aloud frameworks plus weak vs. better answers.
              </p>
            </Link>

            <Link
              to="/mock-interview"
              className="group p-5 rounded-2xl bg-slate-50/80 border border-slate-200 hover:border-brand-purple/60 hover:bg-white transition-all space-y-2"
            >
              <div className="flex items-center gap-2 text-brand-purple">
                <Mic className="w-4 h-4" />
                <span className="text-xs font-bold uppercase tracking-wider">02 · Practice</span>
              </div>
              <h3 className="text-sm font-bold text-brand-navy group-hover:text-brand-purple">
                Timed Mock Interviews
              </h3>
              <p className="text-xs text-slate-600 leading-relaxed">
                Run randomized questions by round, role, or company with a live countdown timer.
              </p>
            </Link>

            <Link
              to="/dashboard"
              className="group p-5 rounded-2xl bg-slate-50/80 border border-slate-200 hover:border-brand-purple/60 hover:bg-white transition-all space-y-2"
            >
              <div className="flex items-center gap-2 text-brand-purple">
                <BarChart3 className="w-4 h-4" />
                <span className="text-xs font-bold uppercase tracking-wider">03 · Track</span>
              </div>
              <h3 className="text-sm font-bold text-brand-navy group-hover:text-brand-purple">
                My Preparation Dashboard
              </h3>
              <p className="text-xs text-slate-600 leading-relaxed">
                See mastered questions, saved bookmarks, and topics that need one more pass.
              </p>
            </Link>
          </div>
        </div>
      </section>
    </div>
  );
};
