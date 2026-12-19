import React, { useState, useEffect } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import { api } from '../api/client';
import { QuestionSummary } from '../api/types';
import { SearchBar } from '../components/common/SearchBar';
import { SeoMeta } from '../components/seo/SeoMeta';
import { CommonQuestionBadge, ReportedByCandidatesBadge, StarBadge } from '../components/common/Badge';
import { Search, ArrowRight, Sparkles } from 'lucide-react';

export const SearchResultsPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const query = searchParams.get('q') || '';
  const [questions, setQuestions] = useState<QuestionSummary[]>([]);
  const [loading, setLoading] = useState(false);
  const [hasSearched, setHasSearched] = useState(false);

  useEffect(() => {
    async function executeSearch() {
      if (!query.trim()) {
        setQuestions([]);
        setHasSearched(false);
        return;
      }
      setLoading(true);
      setHasSearched(true);
      try {
        const res = await api.getQuestions({ search: query.trim() });
        setQuestions(res.results);
      } catch (e) {
        console.error('Search failed:', e);
      } finally {
        setLoading(false);
      }
    }
    executeSearch();
  }, [query]);

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      <SeoMeta
        title={query ? `Search results for "${query}"` : 'Search Interview Questions'}
        description="Search through CodexPetra's comprehensive HR interview question bank with 6 answer profiles per question."
        canonicalPath="search"
      />

      {/* Search Header */}
      <div className="space-y-4">
        <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-brand-purple">
          <Search className="w-4 h-4" />
          <span>Instant Interview Search</span>
        </div>
        <h1 className="text-2xl sm:text-3xl font-extrabold text-brand-navy">
          Search HR Questions & Answers
        </h1>
        <SearchBar
          initialQuery={query}
          onSearchChange={(q: string) => {
            const next = new URLSearchParams(searchParams);
            if (q) next.set('q', q);
            else next.delete('q');
            setSearchParams(next);
          }}
        />
      </div>

      {/* Results Section */}
      <div>
        {loading ? (
          <div className="text-center py-12 text-slate-400">Searching questions database...</div>
        ) : !hasSearched ? (
          <div className="bg-white rounded-3xl border border-brand-purple-border p-8 text-center space-y-3">
            <Sparkles className="w-8 h-8 text-brand-purple mx-auto" />
            <h3 className="font-bold text-slate-800 text-base">Search by Keyword, Role, or Company</h3>
            <p className="text-xs text-slate-500 max-w-md mx-auto">
              Type any question like "tell me about yourself", "leadership", "accenture", or "salary" to discover complete sample responses.
            </p>
          </div>
        ) : questions.length === 0 ? (
          <div className="bg-white rounded-3xl border border-dashed border-slate-300 p-12 text-center space-y-2">
            <p className="font-semibold text-slate-700">No questions matched "{query}"</p>
            <p className="text-xs text-slate-500">Try searching with broader terms or browse all categories.</p>
            <Link to="/" className="text-xs font-bold text-brand-purple underline inline-block pt-2">
              Browse All Questions
            </Link>
          </div>
        ) : (
          <div className="space-y-4">
            <p className="text-xs font-semibold text-slate-500">
              Found {questions.length} matching question{questions.length > 1 ? 's' : ''} for "{query}":
            </p>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {questions.map((q) => (
                <Link
                  key={q.id}
                  to={`/questions/${q.slug}`}
                  className="group bg-white rounded-2xl border border-brand-purple-border hover:border-brand-purple/60 p-5 shadow-sm hover:shadow-soft-purple transition-all flex flex-col justify-between space-y-3"
                >
                  <div className="space-y-2">
                    <div className="flex flex-wrap items-center gap-1.5">
                      <span className="px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-100 text-slate-700">
                        {q.category.name}
                      </span>
                      {q.is_common ? (
                        <CommonQuestionBadge />
                      ) : (
                        <ReportedByCandidatesBadge companyName={q.company_name || undefined} />
                      )}
                      {q.is_star_method && <StarBadge />}
                    </div>
                    <h3 className="text-base font-bold text-slate-900 group-hover:text-brand-purple transition-colors">
                      {q.text}
                    </h3>
                  </div>

                  <div className="pt-2 border-t border-slate-100 flex items-center justify-between text-xs text-brand-purple font-semibold">
                    <span>View 6 Profiles</span>
                    <ArrowRight className="w-3.5 h-3.5 group-hover:translate-x-1 transition-transform" />
                  </div>
                </Link>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
