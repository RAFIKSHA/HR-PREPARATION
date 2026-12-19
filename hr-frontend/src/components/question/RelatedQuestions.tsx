import React from 'react';
import { Link } from 'react-router-dom';
import { RelatedQuestion } from '../../api/types';
import { ArrowRight, Link2, Clock } from 'lucide-react';

interface RelatedQuestionsProps {
  questions: RelatedQuestion[];
}

export const RelatedQuestions: React.FC<RelatedQuestionsProps> = ({ questions }) => {
  if (!questions || questions.length === 0) return null;

  const getCompanyInitial = (companyName?: string | null) => {
    if (!companyName) return 'CP';
    if (companyName.toLowerCase().includes('google')) return 'G';
    if (companyName.toLowerCase().includes('microsoft')) return 'M';
    if (companyName.toLowerCase().includes('amazon')) return 'A';
    if (companyName.toLowerCase().includes('tcs')) return 'TCS';
    if (companyName.toLowerCase().includes('infosys')) return 'INF';
    if (companyName.toLowerCase().includes('swiggy')) return 'SW';
    if (companyName.toLowerCase().includes('zoho')) return 'ZH';
    return companyName.substring(0, 2).toUpperCase();
  };

  const getDifficulty = (idx: number) => {
    if (idx % 3 === 0) return { label: 'Easy', color: 'bg-emerald-50 text-emerald-700 border-emerald-200' };
    if (idx % 3 === 1) return { label: 'Medium', color: 'bg-amber-50 text-amber-700 border-amber-200' };
    return { label: 'Advanced', color: 'bg-purple-50 text-purple-700 border-purple-200' };
  };

  return (
    <div className="space-y-4">
      {/* Section Header */}
      <div className="flex items-center justify-between pb-1">
        <div className="flex items-center gap-2 text-slate-800 dark:text-white font-extrabold text-sm sm:text-base">
          <Link2 className="w-4 h-4 text-brand-purple" />
          <span>Related HR Interview Questions</span>
        </div>

        <Link
          to="/"
          className="inline-flex items-center gap-1 text-xs font-bold text-brand-purple hover:text-brand-purple-hover transition-colors"
        >
          <span>View All Questions</span>
          <ArrowRight className="w-3.5 h-3.5" />
        </Link>
      </div>

      {/* Grid of Related Cards Matching Screenshot */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
        {questions.slice(0, 4).map((q, idx) => {
          const diff = getDifficulty(idx);
          const initial = getCompanyInitial(q.company_name);

          return (
            <Link
              key={q.id}
              to={`/questions/${q.slug}`}
              className="group bg-white dark:bg-[#0B101D] p-4 rounded-2xl border border-slate-200/90 dark:border-slate-800/80 hover:border-brand-purple hover:shadow-xs transition-all duration-200 flex flex-col justify-between space-y-3"
            >
              <div className="flex items-start gap-3">
                {/* Company Logo Icon Badge */}
                <div className="w-8 h-8 rounded-xl bg-purple-50 dark:bg-purple-950/80 border border-purple-200/70 dark:border-purple-800/50 flex items-center justify-center font-black text-xs text-brand-purple dark:text-purple-300 shrink-0">
                  {initial}
                </div>

                <div className="space-y-1 flex-1 min-w-0">
                  <p className="text-xs sm:text-sm font-bold text-slate-800 dark:text-slate-100 group-hover:text-brand-purple transition-colors line-clamp-2">
                    {q.text}
                  </p>

                  <div className="flex flex-wrap items-center gap-1.5 pt-1 text-[11px] text-slate-400">
                    <span className="font-semibold text-slate-600 dark:text-slate-300">
                      {q.company_name || 'Common'}
                    </span>
                    <span>•</span>
                    <span className={`px-1.5 py-0.2 rounded-md font-bold text-[10px] border ${diff.color}`}>
                      {diff.label}
                    </span>
                    <span>•</span>
                    <span className="flex items-center gap-0.5">
                      <Clock className="w-2.5 h-2.5" /> 2 min
                    </span>
                  </div>
                </div>
              </div>

              {/* Right Arrow Action */}
              <div className="flex justify-end pt-1">
                <div className="w-6 h-6 rounded-full bg-slate-100 dark:bg-slate-800 text-slate-400 group-hover:bg-brand-purple group-hover:text-white flex items-center justify-center transition-all">
                  <ArrowRight className="w-3 h-3 group-hover:translate-x-0.5 transition-transform" />
                </div>
              </div>
            </Link>
          );
        })}
      </div>
    </div>
  );
};