import React, { useState, useEffect } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import {
  Sparkles,
  ArrowRight,
  Filter,
  CheckCircle,
  Briefcase,
  Building2,
  GraduationCap,
  Layers,
  ChevronRight,
} from 'lucide-react';
import { api } from '../api/client';
import { Category, Role, Company, QuestionSummary } from '../api/types';
import { SearchBar } from '../components/common/SearchBar';
import { ReportedByCandidatesBadge, StarBadge, CommonQuestionBadge } from '../components/common/Badge';
import { SeoMeta } from '../components/seo/SeoMeta';
import { MainNavSnippetCard } from '../components/common/MainNavSnippet';

export const HomePage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const [categories, setCategories] = useState<Category[]>([]);
  const [roles, setRoles] = useState<Role[]>([]);
  const [companies, setCompanies] = useState<Company[]>([]);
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
        const [catData, roleData, compData] = await Promise.all([
          api.getCategories(),
          api.getRoles(),
          api.getCompanies(),
        ]);
        setCategories(catData);
        setRoles(roleData);
        setCompanies(compData);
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

  const scrollToQuestions = () => {
    setTimeout(() => {
      document.getElementById('questions-section')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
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
      scrollToQuestions();
    }
  };

  return (
    <div className="space-y-12 pb-16 animate-fade-in">
      <SeoMeta
        title="Prepare Smart. Speak Confidently. Get Hired"
        description="Free HR interview preparation portal for Indian students and job seekers. Genuine, human-like answers across 6 profiles: Fresher, Experienced, Technical, Simple English, Professional, and Internship."
      />

      {/* Hero Section with official codexpetra.com grid overlay */}
      <section className="relative overflow-hidden pt-12 pb-16 md:pt-16 md:pb-20 bg-gradient-to-b from-brand-purple-light/70 via-white to-slate-50 border-b border-brand-purple-border">
        <div className="absolute inset-0 bg-cx-grid pointer-events-none" />
        <div className="relative z-10 max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 text-center space-y-6 animate-slide-up">
          {/* Official Logo Banner */}
          <div className="flex justify-center mb-2">
            <img
              src="/logo.png"
              alt="CodexPetra Official Logo"
              className="h-16 sm:h-20 w-auto object-contain rounded-2xl shadow-sm border border-brand-purple-border/60 bg-white p-1 hover:scale-105 transition-transform"
            />
          </div>

          {/* Tagline Pill */}
          <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider bg-brand-purple-light text-brand-purple border border-brand-purple-border shadow-xs">
            <Sparkles className="w-3.5 h-3.5 text-brand-purple" />
            <span>CodexPetra HR Portal • 100% Free Preparation</span>
          </div>

          {/* Main Title */}
          <h1 className="text-3xl sm:text-5xl lg:text-6xl font-extrabold text-brand-navy tracking-tight leading-tight">
            Prepare Smart. Speak Confidently.{' '}
            <span className="text-cx-hero-gradient">
              Get Hired.
            </span>
          </h1>

          {/* Subtitle */}
          <p className="max-w-2xl mx-auto text-base sm:text-lg text-slate-600 leading-relaxed">
            The only portal where <strong>every single question</strong> features <strong>six realistic answer versions</strong> tailored for Indian campus placements and tech hiring rounds.
          </p>

          {/* Centered Search Bar */}
          <div className="max-w-2xl mx-auto pt-2">
            <SearchBar placeholder="Search 'Tell me about yourself', 'TCS night shifts', or topics..." />
          </div>

          {/* 6 Profile Badges Teaser */}
          <div className="pt-4 flex flex-wrap items-center justify-center gap-2 text-xs font-semibold text-slate-600">
            <span className="text-slate-400 font-normal">Every question contains:</span>
            <span className="px-2.5 py-1 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200">
              🎓 Fresher
            </span>
            <span className="px-2.5 py-1 rounded-lg bg-indigo-50 text-indigo-700 border border-indigo-200">
              💼 Experienced
            </span>
            <span className="px-2.5 py-1 rounded-lg bg-blue-50 text-blue-700 border border-blue-200">
              ⚡ Technical
            </span>
            <span className="px-2.5 py-1 rounded-lg bg-purple-50 text-purple-700 border border-purple-200">
              🗣️ Simple English
            </span>
            <span className="px-2.5 py-1 rounded-lg bg-slate-100 text-slate-800 border border-slate-300">
              👔 Professional
            </span>
            <span className="px-2.5 py-1 rounded-lg bg-amber-50 text-amber-700 border border-amber-200">
              🚀 Internship
            </span>
          </div>
        </div>
      </section>

      {/* Role Quick Selector Pills */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-2">
            <Briefcase className="w-5 h-5 text-brand-purple" />
            <h2 className="text-base font-bold text-brand-navy">
              Explore by Core Tech & Campus Roles ({roles.length})
            </h2>
          </div>
          <span className="text-xs text-slate-400 font-medium">Click to filter</span>
        </div>

        <div className="flex overflow-x-auto no-scrollbar gap-2.5 pb-2">
          <button
            onClick={() => setFilter('role', '', false)}
            className={`px-3.5 py-2 rounded-xl text-xs font-semibold whitespace-nowrap border transition-all ${
              !selectedRole
                ? 'bg-brand-navy text-white border-brand-navy shadow-sm'
                : 'bg-white text-slate-700 border-slate-200 hover:border-brand-purple/50'
            }`}
          >
            All Roles
          </button>
          {roles.map((r) => {
            const isSelected = selectedRole.toLowerCase() === r.slug.toLowerCase();
            return (
              <button
                key={r.id}
                onClick={() => setFilter('role', isSelected ? '' : r.slug, !isSelected)}
                className={`px-3.5 py-2 rounded-xl text-xs font-semibold whitespace-nowrap border transition-all ${
                  isSelected
                    ? 'bg-brand-purple text-white border-brand-purple shadow-sm'
                    : 'bg-white text-slate-700 border-slate-200 hover:border-brand-purple/50 hover:bg-slate-50'
                }`}
              >
                {r.name}
              </button>
            );
          })}
        </div>
      </section>

      {/* Category Grid */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-2">
            <Layers className="w-5 h-5 text-brand-purple" />
            <h2 className="text-base font-bold text-brand-navy">
              Interview Categories
            </h2>
          </div>
          {selectedCategory && (
            <button
              onClick={() => setFilter('category', '')}
              className="text-xs text-brand-purple hover:underline font-semibold"
            >
              Clear Category Filter
            </button>
          )}
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
          {categories.map((cat) => {
            const isSelected = selectedCategory.toLowerCase() === cat.slug.toLowerCase();
            return (
              <button
                key={cat.id}
                onClick={() => setFilter('category', isSelected ? '' : cat.slug, !isSelected)}
                className={`p-3.5 rounded-2xl border text-left transition-all flex flex-col justify-between ${
                  isSelected
                    ? 'bg-brand-purple-light border-brand-purple text-brand-purple ring-2 ring-brand-purple/20 shadow-xs'
                    : 'bg-white border-brand-purple-border hover:border-brand-purple/50 hover:shadow-xs text-slate-800'
                }`}
              >
                <div className="font-bold text-xs line-clamp-1">{cat.name}</div>
                <div className="text-[11px] text-slate-500 mt-2 flex items-center justify-between">
                  <span>{cat.question_count || 0} questions</span>
                  <ChevronRight className="w-3 h-3 text-slate-400" />
                </div>
              </button>
            );
          })}
        </div>
      </section>

      {/* Questions Listing */}
      <section id="questions-section" className="scroll-mt-20 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-5">
        <div className="flex items-center justify-between mb-4 pb-3 border-b border-slate-200">
          <div className="flex items-center gap-2">
            <h2 className="text-xl font-extrabold text-brand-navy">
              Interview Questions
            </h2>
            <span className="px-2 py-0.5 rounded-full text-xs font-bold bg-brand-purple-light text-brand-purple">
              {totalCount} Questions
            </span>
          </div>

          {(selectedCategory || selectedRole || selectedCompany) && (
            <button
              onClick={() => {
                setSearchParams(new URLSearchParams());
              }}
              className="text-xs font-semibold text-rose-600 hover:underline"
            >
              Reset All Filters
            </button>
          )}
        </div>

        {loading ? (
          <div className="p-12 text-center text-slate-400">Loading questions...</div>
        ) : questions.length === 0 ? (
          <div className="bg-white rounded-3xl border border-dashed border-slate-300 p-12 text-center space-y-3">
            <p className="text-base font-semibold text-slate-700">No questions found</p>
            <p className="text-xs text-slate-500">Try adjusting your role or category filters above.</p>
          </div>
        ) : (
          <>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {questions.map((q) => (
              <Link
                key={q.id}
                to={`/questions/${q.slug}`}
                className="group bg-white rounded-2xl border border-brand-purple-border hover:border-brand-purple/60 p-5 shadow-sm hover:-translate-y-1 hover:shadow-xl transition-all duration-200 flex flex-col justify-between space-y-4"
              >
                <div className="space-y-3">
                  <div className="flex flex-wrap items-center gap-1.5">
                    <span className="px-2.5 py-0.5 rounded-md text-[11px] font-semibold bg-slate-100 text-slate-700">
                      {q.category.name}
                    </span>

                    {q.mapped_companies_count && q.mapped_companies_count > 1 ? (
                      <span className="px-2.5 py-0.5 rounded-md text-[11px] font-bold bg-indigo-50 text-indigo-700 border border-indigo-200">
                        Common across {q.mapped_companies_count} companies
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

                <div className="pt-3 border-t border-slate-100 flex items-center justify-between text-xs">
                  <div className="flex items-center gap-1 text-slate-500">
                    <span className="font-medium text-brand-navy">6 Profiles:</span>
                    <span className="text-[11px] text-slate-400">
                      Fresher • Exp • Tech • Simple • Pro • Intern
                    </span>
                  </div>

                  <div className="flex items-center gap-1 text-brand-purple font-semibold group-hover:translate-x-1 transition-transform">
                    <span>View</span>
                    <ArrowRight className="w-3.5 h-3.5" />
                  </div>
                </div>
              </Link>
            ))}
          </div>
          {totalCount > 20 && (
            <div className="flex items-center justify-between pt-6 mt-6 border-t border-slate-200">
              <button
                disabled={currentPage <= 1}
                onClick={() => {
                  setFilter('page', currentPage > 2 ? String(currentPage - 1) : '');
                  window.scrollTo({ top: 450, behavior: 'smooth' });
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
                  window.scrollTo({ top: 450, behavior: 'smooth' });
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

      {/* Main Site Integration Snippet */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <MainNavSnippetCard />
      </section>
    </div>
  );
};
