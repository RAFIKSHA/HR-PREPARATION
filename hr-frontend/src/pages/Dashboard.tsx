import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Bookmark, CheckCircle2, Mic, ArrowRight, Trophy } from 'lucide-react';
import { api } from '../api/client';
import { CandidateProgressItem } from '../api/types';
import { SeoMeta } from '../components/seo/SeoMeta';

export const DashboardPage: React.FC = () => {
  const [items, setItems] = useState<CandidateProgressItem[]>([]);
  const [summary, setSummary] = useState({ learned: 0, bookmarked: 0, practiced: 0 });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api
      .getProgress()
      .then((res) => {
        setItems(res.items);
        setSummary(res.summary);
      })
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8 animate-fade-in">
      <SeoMeta
        title="My Preparation Dashboard"
        description="Track your learned interview questions, bookmarks, mock interview confidence, and practice attempts."
        canonicalPath="dashboard"
      />

      <section className="rounded-3xl border border-brand-purple-border bg-gradient-to-r from-purple-50 via-white to-indigo-50 p-8 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div className="space-y-2">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-bold bg-brand-purple-light text-brand-purple">
            <Trophy className="w-3.5 h-3.5" />
            <span>My Preparation Dashboard</span>
          </div>
          <h1 className="text-3xl font-extrabold text-brand-navy">Your Interview Progress</h1>
          <p className="text-xs text-slate-600">
            All bookmarks, mastered answers, and mock confidence scores are saved automatically.
          </p>
        </div>

        <Link
          to="/mock-interview"
          className="btn-cx-primary inline-flex items-center gap-2 px-5 py-2.5 rounded-xl text-xs font-bold text-white shrink-0"
        >
          <Mic className="w-3.5 h-3.5" />
          <span>Start Mock Interview</span>
        </Link>
      </section>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div className="bg-white rounded-2xl border border-emerald-200 p-5 flex items-center gap-4">
          <div className="w-11 h-11 rounded-xl bg-emerald-50 text-emerald-600 flex items-center justify-center">
            <CheckCircle2 className="w-6 h-6" />
          </div>
          <div>
            <div className="text-2xl font-extrabold text-brand-navy">{summary.learned}</div>
            <div className="text-xs text-slate-500 font-semibold">Questions Mastered</div>
          </div>
        </div>

        <div className="bg-white rounded-2xl border border-purple-200 p-5 flex items-center gap-4">
          <div className="w-11 h-11 rounded-xl bg-purple-50 text-brand-purple flex items-center justify-center">
            <Bookmark className="w-6 h-6" />
          </div>
          <div>
            <div className="text-2xl font-extrabold text-brand-navy">{summary.bookmarked}</div>
            <div className="text-xs text-slate-500 font-semibold">Bookmarked</div>
          </div>
        </div>

        <div className="bg-white rounded-2xl border border-blue-200 p-5 flex items-center gap-4">
          <div className="w-11 h-11 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center">
            <Mic className="w-6 h-6" />
          </div>
          <div>
            <div className="text-2xl font-extrabold text-brand-navy">{summary.practiced}</div>
            <div className="text-xs text-slate-500 font-semibold">Practiced in Mock</div>
          </div>
        </div>
      </div>

      {loading ? (
        <div className="py-12 text-center text-slate-400">Loading your progress...</div>
      ) : items.length === 0 ? (
        <div className="bg-white rounded-3xl border border-dashed border-slate-300 p-12 text-center space-y-3">
          <p className="font-bold text-slate-700">No tracked questions yet</p>
          <p className="text-xs text-slate-500">
            Bookmark any question, click "Mark Mastered", or complete a Mock Interview to see your progress here.
          </p>
          <Link
            to="/"
            className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold bg-brand-purple text-white"
          >
            <span>Explore Questions</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>
      ) : (
        <div className="bg-white rounded-3xl border border-slate-200 divide-y divide-slate-100">
          {items.map((item) => (
            <Link
              key={item.id}
              to={`/questions/${item.question_slug}`}
              className="p-4 sm:p-5 flex items-center justify-between gap-4 hover:bg-slate-50 transition-colors"
            >
              <div className="space-y-1">
                <div className="flex flex-wrap items-center gap-2">
                  <span className="px-2 py-0.5 rounded bg-slate-100 text-slate-600 text-[10px] font-bold uppercase">
                    {item.interview_round}
                  </span>
                  {item.is_learned && (
                    <span className="px-2 py-0.5 rounded bg-emerald-50 text-emerald-700 text-[10px] font-bold">
                      Mastered
                    </span>
                  )}
                  {item.is_bookmarked && (
                    <span className="px-2 py-0.5 rounded bg-purple-50 text-brand-purple text-[10px] font-bold">
                      Saved
                    </span>
                  )}
                  {item.confidence_rating > 0 && (
                    <span className="text-[11px] font-semibold text-amber-600">
                      Confidence: {item.confidence_rating}/5
                    </span>
                  )}
                </div>
                <p className="text-sm font-bold text-brand-navy">{item.question_text}</p>
              </div>
              <ArrowRight className="w-4 h-4 text-brand-purple shrink-0" />
            </Link>
          ))}
        </div>
      )}
    </div>
  );
};
