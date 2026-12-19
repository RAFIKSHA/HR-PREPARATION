import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { api } from '../api/client';
import { Role, QuestionSummary } from '../api/types';
import { SeoMeta } from '../components/seo/SeoMeta';
import { CommonQuestionBadge, ReportedByCandidatesBadge, StarBadge } from '../components/common/Badge';
import { Briefcase, ArrowRight, ArrowLeft } from 'lucide-react';

export const RoleListPage: React.FC = () => {
  const { slug } = useParams<{ slug: string }>();
  const [role, setRole] = useState<Role | null>(null);
  const [roles, setRoles] = useState<Role[]>([]);
  const [questions, setQuestions] = useState<QuestionSummary[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadData() {
      setLoading(true);
      try {
        const allRoles = await api.getRoles();
        setRoles(allRoles);
        const currentRole = allRoles.find((r: Role) => r.slug.toLowerCase() === slug?.toLowerCase()) || allRoles[0];
        setRole(currentRole);

        if (currentRole) {
          const res = await api.getQuestions({ role: currentRole.slug });
          setQuestions(res.results);
        }
      } catch (e) {
        console.error('Failed to load role questions:', e);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, [slug]);

  const activeRoleSlug = role?.slug || slug || 'sde-backend';

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      {role && (
        <SeoMeta
          title={`${role.name} Interview Questions`}
          description={`HR interview questions, behavioral guidance, and 6 sample responses tailored for ${role.name}.`}
          canonicalPath={`roles/${role.slug}`}
        />
      )}

      {/* Role Navigation Bar */}
      <div className="flex overflow-x-auto no-scrollbar gap-2 pb-2">
        {roles.map((r) => {
          const isActive = r.slug.toLowerCase() === activeRoleSlug.toLowerCase();
          return (
            <Link
              key={r.id}
              to={`/roles/${r.slug}`}
              className={`px-3.5 py-2 rounded-xl text-xs font-semibold whitespace-nowrap border transition-all ${
                isActive
                  ? 'bg-brand-purple text-white border-brand-purple shadow-sm'
                  : 'bg-white text-slate-700 border-slate-200 hover:border-brand-purple/50'
              }`}
            >
              {r.name}
            </Link>
          );
        })}
      </div>

      {/* Role Header */}
      {role && (
        <div className="bg-white rounded-3xl border border-brand-purple-border p-6 md:p-8 shadow-sm space-y-3">
          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-brand-purple">
            <Briefcase className="w-4 h-4" />
            <span>Target Role Focus</span>
          </div>
          <h1 className="text-2xl sm:text-3xl font-extrabold text-brand-navy">
            {role.name} HR Interview Questions
          </h1>
          <p className="text-sm text-slate-600 max-w-3xl leading-relaxed">
            {role.description}
          </p>
        </div>
      )}

      {/* Questions List */}
      <div>
        <h2 className="text-lg font-bold text-brand-navy mb-4">
          Recommended Questions for this Role ({questions.length})
        </h2>

        {loading ? (
          <div className="text-center py-12 text-slate-400">Loading role questions...</div>
        ) : questions.length === 0 ? (
          <div className="bg-white rounded-3xl border border-dashed border-slate-300 p-12 text-center space-y-2">
            <p className="font-semibold text-slate-700">No role-specific questions yet.</p>
            <p className="text-xs text-slate-500">Check out our common HR questions on the homepage.</p>
            <Link to="/" className="text-xs font-bold text-brand-purple underline inline-block pt-2">
              Back to All Questions
            </Link>
          </div>
        ) : (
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
                  <span>Explore 6 Profiles</span>
                  <ArrowRight className="w-3.5 h-3.5 group-hover:translate-x-1 transition-transform" />
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};
