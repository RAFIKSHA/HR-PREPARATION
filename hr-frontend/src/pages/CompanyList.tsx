import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { api } from '../api/client';
import { Company, QuestionSummary } from '../api/types';
import { SeoMeta } from '../components/seo/SeoMeta';
import { ReportedByCandidatesBadge, StarBadge, CommonQuestionBadge } from '../components/common/Badge';
import {
  Building2,
  ArrowRight,
  AlertTriangle,
  ExternalLink,
  CalendarCheck,
  Layers,
  Cpu,
  HeartHandshake,
  HelpCircle,
  Play,
} from 'lucide-react';

export const CompanyListPage: React.FC = () => {
  const { slug } = useParams<{ slug: string }>();
  const [company, setCompany] = useState<Company | null>(null);
  const [questions, setQuestions] = useState<QuestionSummary[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadData() {
      if (!slug) return;
      setLoading(true);
      try {
        const [compData, res] = await Promise.all([
          api.getCompanyDetail(slug),
          api.getQuestions({ company: slug }),
        ]);
        setCompany(compData);
        setQuestions(res.results);
      } catch (e) {
        console.error('Failed to load company profile:', e);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, [slug]);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8 animate-fade-in">
      {company && (
        <SeoMeta
          title={`${company.name} Interview Guide & Questions`}
          description={`Prepare for ${company.name} interviews: hiring stages, aptitude pattern, values, culture, and mapped interview questions.`}
          canonicalPath={`companies/${company.slug}`}
        />
      )}

      <div className="flex items-center justify-between">
        <Link to="/companies" className="text-xs font-bold text-brand-purple hover:underline">
          ← All Companies by Industry
        </Link>
        {company?.last_verified && (
          <span className="inline-flex items-center gap-1 text-[11px] font-semibold text-slate-500">
            <CalendarCheck className="w-3.5 h-3.5 text-emerald-600" />
            <span>Last Verified: {company.last_verified}</span>
          </span>
        )}
      </div>

      {/* Company Header & Intelligence */}
      {company && (
        <div className="space-y-6">
          <div className="bg-white rounded-3xl border border-brand-purple-border p-6 sm:p-8 shadow-sm space-y-4">
            <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
              <div className="space-y-2">
                <div className="flex flex-wrap items-center gap-2">
                  <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold bg-purple-50 text-brand-purple border border-purple-200/70">
                    <Building2 className="w-3.5 h-3.5" />
                    <span>{company.company_type_name || company.industry}</span>
                  </span>
                </div>
                <h1 className="text-2xl sm:text-3xl font-extrabold text-brand-navy">
                  {company.name}
                </h1>
                <p className="text-sm text-slate-600 max-w-3xl leading-relaxed">
                  {company.business_model || company.description}
                </p>
              </div>

              <div className="flex flex-wrap gap-2.5 shrink-0">
                {company.careers_url && (
                  <a
                    href={company.careers_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-bold bg-slate-100 text-slate-800 hover:bg-slate-200 transition-colors"
                  >
                    <span>Official Careers</span>
                    <ExternalLink className="w-3.5 h-3.5" />
                  </a>
                )}
                <Link
                  to={`/mock-interview`}
                  className="btn-cx-primary inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-bold text-white"
                >
                  <Play className="w-3.5 h-3.5 fill-current" />
                  <span>Mock Interview</span>
                </Link>
              </div>
            </div>

            <div className="inline-flex items-start gap-2 bg-amber-50 border border-amber-200/80 px-3.5 py-2.5 rounded-xl text-xs text-amber-900">
              <AlertTriangle className="w-4 h-4 text-amber-600 shrink-0 mt-0.5" />
              <span>
                <strong>Verification Note:</strong> Interview stages and candidate-reported questions reflect public reports and general patterns. Always confirm current hiring policies on {company.name}'s official careers page.
              </span>
            </div>
          </div>

          {/* Profile Details Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {company.interview_stages && company.interview_stages.length > 0 && (
              <div className="bg-white rounded-2xl border border-slate-200 p-5 space-y-3">
                <h2 className="text-sm font-extrabold text-brand-navy flex items-center gap-1.5">
                  <Layers className="w-4 h-4 text-brand-purple" />
                  <span>Typical Interview Stages</span>
                </h2>
                <ol className="space-y-1.5 text-xs text-slate-700 list-decimal list-inside">
                  {company.interview_stages.map((s, i) => (
                    <li key={i}>{s}</li>
                  ))}
                </ol>
                {company.aptitude_pattern && (
                  <p className="text-[11px] text-slate-500 pt-2 border-t border-slate-100">
                    <strong>Assessment Note:</strong> {company.aptitude_pattern}
                  </p>
                )}
              </div>
            )}

            <div className="bg-white rounded-2xl border border-slate-200 p-5 space-y-3">
              <h2 className="text-sm font-extrabold text-brand-navy flex items-center gap-1.5">
                <Cpu className="w-4 h-4 text-blue-600" />
                <span>Tech Stack & Products</span>
              </h2>
              {company.products_services && company.products_services.length > 0 && (
                <div className="text-xs text-slate-600">
                  <strong>Products:</strong> {company.products_services.join(', ')}
                </div>
              )}
              {company.major_technologies && company.major_technologies.length > 0 && (
                <div className="flex flex-wrap gap-1.5 pt-1">
                  {company.major_technologies.map((t, i) => (
                    <span key={i} className="px-2 py-0.5 rounded bg-slate-100 text-slate-700 text-[11px] font-semibold">
                      {t}
                    </span>
                  ))}
                </div>
              )}
            </div>

            <div className="bg-white rounded-2xl border border-slate-200 p-5 space-y-3">
              <h2 className="text-sm font-extrabold text-brand-navy flex items-center gap-1.5">
                <HeartHandshake className="w-4 h-4 text-emerald-600" />
                <span>Values & Culture</span>
              </h2>
              {company.company_values && company.company_values.length > 0 && (
                <div className="flex flex-wrap gap-1.5">
                  {company.company_values.map((v, i) => (
                    <span key={i} className="px-2.5 py-0.5 rounded-full bg-emerald-50 text-emerald-800 border border-emerald-200 text-[11px] font-semibold">
                      {v}
                    </span>
                  ))}
                </div>
              )}
              {company.work_culture && (
                <p className="text-xs text-slate-600 leading-relaxed">{company.work_culture}</p>
              )}
            </div>
          </div>

          {company.questions_to_ask && company.questions_to_ask.length > 0 && (
            <div className="bg-purple-50/50 rounded-2xl border border-purple-200/70 p-5 space-y-2.5">
              <h2 className="text-sm font-extrabold text-brand-purple flex items-center gap-1.5">
                <HelpCircle className="w-4 h-4" />
                <span>Smart Questions You Can Ask {company.name} Interviewers</span>
              </h2>
              <ul className="space-y-1 text-xs text-slate-700">
                {company.questions_to_ask.map((q, i) => (
                  <li key={i}>• {q}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}

      {/* Mapped Questions List */}
      <div className="space-y-4">
        <h2 className="text-lg font-extrabold text-brand-navy">
          Mapped Interview Questions ({questions.length})
        </h2>

        {loading ? (
          <div className="py-12 text-center text-slate-400">Loading mapped questions...</div>
        ) : questions.length === 0 ? (
          <div className="bg-white rounded-3xl border border-dashed border-slate-300 p-10 text-center space-y-2">
            <p className="text-sm font-semibold text-slate-700">
              No company-specific questions mapped yet—explore common industry & technical rounds on the homepage.
            </p>
            <Link to="/" className="text-xs font-bold text-brand-purple underline">
              Browse All Questions
            </Link>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {questions.map((q) => (
              <Link
                key={q.id}
                to={`/questions/${q.slug}`}
                className="group bg-white rounded-2xl border border-brand-purple-border hover:border-brand-purple/60 p-5 shadow-sm hover:-translate-y-1 hover:shadow-xl transition-all duration-200 flex flex-col justify-between space-y-4"
              >
                <div className="space-y-2.5">
                  <div className="flex flex-wrap items-center gap-1.5">
                    <span className="px-2.5 py-0.5 rounded-md text-[11px] font-semibold bg-slate-100 text-slate-700">
                      {q.category.name}
                    </span>
                    {q.is_common ? (
                      <CommonQuestionBadge />
                    ) : (
                      <ReportedByCandidatesBadge companyName={company?.name} />
                    )}
                    {q.is_star_method && <StarBadge />}
                  </div>
                  <h3 className="text-base font-bold text-slate-900 group-hover:text-brand-purple transition-colors">
                    {q.text}
                  </h3>
                </div>

                <div className="pt-3 border-t border-slate-100 flex items-center justify-between text-xs">
                  <span className="text-[11px] text-slate-400">
                    {q.mapped_companies_count && q.mapped_companies_count > 1
                      ? `Common across ${q.mapped_companies_count} companies`
                      : '6 Answer Profiles'}
                  </span>
                  <div className="flex items-center gap-1 text-brand-purple font-semibold group-hover:translate-x-1 transition-transform">
                    <span>Prepare</span>
                    <ArrowRight className="w-3.5 h-3.5" />
                  </div>
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};
