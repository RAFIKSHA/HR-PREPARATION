import React from 'react';
import { AnswerProfileType } from '../../api/types';
import { Star, AlertCircle, Building2, Briefcase } from 'lucide-react';

interface ProfileBadgeProps {
  profile: AnswerProfileType;
  label?: string;
  size?: 'sm' | 'md';
}

export const ProfileBadge: React.FC<ProfileBadgeProps> = ({ profile, label, size = 'md' }) => {
  const styles: Record<AnswerProfileType, { bg: string; text: string; border: string }> = {
    fresher: { bg: 'bg-emerald-50', text: 'text-emerald-700', border: 'border-emerald-200' },
    experienced: { bg: 'bg-indigo-50', text: 'text-indigo-700', border: 'border-indigo-200' },
    technical: { bg: 'bg-blue-50', text: 'text-blue-700', border: 'border-blue-200' },
    simple: { bg: 'bg-purple-50', text: 'text-purple-700', border: 'border-purple-200' },
    professional: { bg: 'bg-slate-100', text: 'text-slate-800', border: 'border-slate-300' },
    internship: { bg: 'bg-amber-50', text: 'text-amber-700', border: 'border-amber-200' },
  };

  const current = styles[profile] || styles.fresher;
  const displayLabel = label || profile.charAt(0).toUpperCase() + profile.slice(1);
  const sizeClass = size === 'sm' ? 'px-2 py-0.5 text-xs' : 'px-2.5 py-1 text-xs font-semibold';

  return (
    <span
      className={`inline-flex items-center rounded-full border ${current.bg} ${current.text} ${current.border} ${sizeClass}`}
    >
      {displayLabel}
    </span>
  );
};

export const StarBadge: React.FC = () => (
  <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-amber-50 text-amber-800 border border-amber-200">
    <Star className="w-3.5 h-3.5 fill-amber-400 text-amber-500" />
    STAR Method
  </span>
);

export const ReportedByCandidatesBadge: React.FC<{ companyName?: string }> = ({ companyName }) => (
  <span
    className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-medium bg-amber-50 text-amber-800 border border-amber-200"
    title="Reported by interview candidates. Not formally verified by company."
  >
    <AlertCircle className="w-3 h-3 text-amber-600" />
    <span>Reported by candidates {companyName ? `(${companyName})` : ''}</span>
  </span>
);

export const CommonQuestionBadge: React.FC = () => (
  <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-medium bg-emerald-50 text-emerald-700 border border-emerald-200">
    <Briefcase className="w-3 h-3" />
    Common HR Question
  </span>
);
