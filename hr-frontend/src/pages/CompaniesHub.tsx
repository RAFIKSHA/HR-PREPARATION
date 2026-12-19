import React, { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { Building2, Search, ArrowRight, Globe, CalendarCheck } from 'lucide-react';
import { api } from '../api/client';
import { Company } from '../api/types';
import { SeoMeta } from '../components/seo/SeoMeta';

export const CompaniesHubPage: React.FC = () => {
  const [companies, setCompanies] = useState<Company[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedIndustry, setSelectedIndustry] = useState<string>('all');
  const [search, setSearch] = useState('');

  useEffect(() => {
    api
      .getCompanies()
      .then((data) => setCompanies(data))
      .finally(() => setLoading(false));
  }, []);

  const industries = useMemo(() => {
    const map = new Map<string, string>();
    companies.forEach((c) => {
      const slug = c.company_type_slug || 'other';
      const name = c.company_type_name || c.industry || 'Other';
      if (!map.has(slug)) map.set(slug, name);
    });
    return Array.from(map.entries()).map(([slug, name]) => ({ slug, name }));
  }, [companies]);

  const filtered = useMemo(() => {
    return companies.filter((c) => {
      const matchInd = selectedIndustry === 'all' || c.company_type_slug === selectedIndustry;
      const matchQuery =
        !search.trim() ||
        c.name.toLowerCase().includes(search.toLowerCase()) ||
        (c.industry || '').toLowerCase().includes(search.toLowerCase()) ||
        (c.major_technologies || []).some((t) => t.toLowerCase().includes(search.toLowerCase()));
      return matchInd && matchQuery;
    });
  }, [companies, selectedIndustry, search]);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8 animate-fade-in">
      <SeoMeta
        title="Explore Companies by Industry"
        description="Explore 55+ global companies across Technology, Fintech, Indian IT, Automotive, Engineering, Consulting, Finance, and Healthcare."
        canonicalPath="companies"
      />

      <section className="rounded-3xl border border-brand-purple-border bg-gradient-to-r from-purple-50 via-white to-indigo-50 p-8 space-y-4">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-bold bg-brand-purple-light text-brand-purple border border-brand-purple-border">
          <Building2 className="w-3.5 h-3.5" />
          <span>{companies.length} Companies Across {industries.length} Industries</span>
        </div>
        <h1 className="text-3xl sm:text-4xl font-extrabold text-brand-navy">
          Explore <span className="text-cx-hero-gradient">Companies</span>
        </h1>
        <p className="text-sm text-slate-600 max-w-2xl">
          Every company profile includes verified business model, interview stages, aptitude patterns, culture notes, official careers links, and mapped questions.
        </p>

        <div className="relative max-w-md pt-2">
          <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2 mt-1" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search company or tech (e.g., Google, Volvo, Embedded C)..."
            className="w-full pl-10 pr-4 py-2.5 rounded-xl border border-slate-200 bg-white text-sm focus:outline-none focus:border-brand-purple"
          />
        </div>
      </section>

      {/* Industry Filter Pills */}
      <div className="flex flex-wrap gap-2">
        <button
          onClick={() => setSelectedIndustry('all')}
          className={`px-3.5 py-2 rounded-xl text-xs font-bold border transition-all ${
            selectedIndustry === 'all'
              ? 'bg-brand-navy text-white border-brand-navy'
              : 'bg-white text-slate-700 border-slate-200 hover:border-brand-purple'
          }`}
        >
          All Industries ({companies.length})
        </button>
        {industries.map((ind) => (
          <button
            key={ind.slug}
            onClick={() => setSelectedIndustry(ind.slug)}
            className={`px-3.5 py-2 rounded-xl text-xs font-bold border transition-all ${
              selectedIndustry === ind.slug
                ? 'bg-brand-purple text-white border-brand-purple'
                : 'bg-white text-slate-700 border-slate-200 hover:border-brand-purple'
            }`}
          >
            {ind.name}
          </button>
        ))}
      </div>

      {loading ? (
        <div className="py-16 text-center text-slate-400">Loading companies...</div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {filtered.map((c) => (
            <Link
              key={c.id}
              to={`/companies/${c.slug}`}
              className="group bg-white rounded-2xl border border-brand-purple-border p-5 hover:-translate-y-1 hover:shadow-xl transition-all duration-200 flex flex-col justify-between space-y-4"
            >
              <div className="space-y-2.5">
                <div className="flex items-center justify-between gap-2">
                  <span className="px-2.5 py-0.5 rounded-md text-[11px] font-bold bg-purple-50 text-brand-purple border border-purple-200/70">
                    {c.company_type_name || c.industry}
                  </span>
                  <span className="text-[11px] font-semibold text-slate-500">
                    {c.question_count || 0} Qs
                  </span>
                </div>

                <h2 className="text-lg font-extrabold text-brand-navy group-hover:text-brand-purple transition-colors">
                  {c.name}
                </h2>
                <p className="text-xs text-slate-600 line-clamp-2">{c.business_model || c.description}</p>

                {c.major_technologies && c.major_technologies.length > 0 && (
                  <div className="flex flex-wrap gap-1 pt-1">
                    {c.major_technologies.slice(0, 4).map((tech, idx) => (
                      <span
                        key={idx}
                        className="px-2 py-0.5 rounded bg-slate-100 text-slate-600 text-[10px] font-semibold"
                      >
                        {tech}
                      </span>
                    ))}
                  </div>
                )}
              </div>

              <div className="pt-3 border-t border-slate-100 flex items-center justify-between text-xs">
                <span className="inline-flex items-center gap-1 text-[11px] text-slate-400">
                  <CalendarCheck className="w-3 h-3" />
                  {c.last_verified ? `Verified ${c.last_verified}` : 'Profile Ready'}
                </span>
                <span className="inline-flex items-center gap-1 text-brand-purple font-bold group-hover:translate-x-1 transition-transform">
                  <span>Open Profile</span>
                  <ArrowRight className="w-3.5 h-3.5" />
                </span>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
};
