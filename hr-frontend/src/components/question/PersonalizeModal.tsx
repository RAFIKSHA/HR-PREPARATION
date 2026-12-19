import React, { useState } from 'react';
import { X, Check, Copy, Wand2, Sparkles, Building2, User, Code2 } from 'lucide-react';
import { AnswerVersion } from '../../api/types';

interface PersonalizeModalProps {
  isOpen: boolean;
  onClose: () => void;
  version: AnswerVersion;
}

export const PersonalizeModal: React.FC<PersonalizeModalProps> = ({
  isOpen,
  onClose,
  version,
}) => {
  const [experienceLevel, setExperienceLevel] = useState<'fresher' | 'junior' | 'senior' | 'intern'>('fresher');
  const [targetOrg, setTargetOrg] = useState<'it-services' | 'product-mnc' | 'startup' | 'saas'>('it-services');
  const [domainStrength, setDomainStrength] = useState<'web' | 'cloud' | 'data' | 'core'>('web');
  const [copied, setCopied] = useState(false);

  if (!isOpen) return null;

  // Compute tailored substitutions
  const getTailoredResponse = () => {
    let text = version.sample_response;

    const companyMap = {
      'it-services': 'Tata Consultancy Services',
      'product-mnc': 'Amazon India',
      'startup': 'Swiggy',
      'saas': 'Zoho',
    };

    const domainMap = {
      'web': 'full-stack web development and REST APIs',
      'cloud': 'cloud infrastructure, CI/CD pipelines, and microservices',
      'data': 'data pipelines, relational SQL optimization, and dashboards',
      'core': 'computer science algorithms and database schema architecture',
    };

    const collegeMap = {
      'fresher': 'my engineering institute',
      'junior': 'my university',
      'senior': 'my college',
      'intern': 'my current engineering program',
    };

    text = text.replace(/\[Company Name\]/g, companyMap[targetOrg]);
    text = text.replace(/\[Current Company\]/g, 'my current technology organization');
    text = text.replace(/\[College Name\]/g, collegeMap[experienceLevel]);
    text = text.replace(/\[Startup\/Company Name\]/g, companyMap[targetOrg]);
    text = text.replace(/\[X LPA\] and \[Y LPA\]/g, '8 LPA and 12 LPA');
    text = text.replace(/\[X to Y LPA\]/g, '14 to 18 LPA');

    return text;
  };

  const tailoredText = getTailoredResponse();

  const handleCopy = () => {
    navigator.clipboard.writeText(tailoredText);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="fixed inset-0 z-50 overflow-y-auto bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
      <div className="bg-white w-full max-w-2xl rounded-3xl shadow-2xl border border-brand-purple-border overflow-hidden">
        {/* Header */}
        <div className="flex items-center justify-between px-6 py-4 bg-gradient-to-r from-brand-purple to-brand-navy-dark text-white">
          <div className="flex items-center gap-2">
            <Wand2 className="w-5 h-5 text-brand-purple-light" />
            <h3 className="font-bold text-base">Quick Personalize (3 Clicks)</h3>
          </div>
          <button
            onClick={onClose}
            className="p-1 rounded-lg text-white/80 hover:text-white hover:bg-white/10 transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Content */}
        <div className="p-6 space-y-6">
          <p className="text-xs text-slate-500">
            Select your background in 3 clicks. Placeholders like company name, college, and domain will be automatically adjusted for you with zero AI.
          </p>

          {/* Click 1: Experience Level */}
          <div>
            <label className="flex items-center gap-1.5 text-xs font-bold text-slate-700 uppercase tracking-wider mb-2">
              <User className="w-3.5 h-3.5 text-brand-purple" />
              <span>1. Your Background</span>
            </label>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
              {[
                { id: 'fresher', label: 'Fresher (0 Yrs)' },
                { id: 'junior', label: 'Junior (1-2 Yrs)' },
                { id: 'senior', label: 'Senior (3+ Yrs)' },
                { id: 'intern', label: 'College Intern' },
              ].map((opt) => (
                <button
                  key={opt.id}
                  onClick={() => setExperienceLevel(opt.id as any)}
                  className={`px-3 py-2 text-xs font-medium rounded-xl border text-center transition-all ${
                    experienceLevel === opt.id
                      ? 'bg-brand-purple text-white border-brand-purple shadow-xs font-semibold'
                      : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
                  }`}
                >
                  {opt.label}
                </button>
              ))}
            </div>
          </div>

          {/* Click 2: Target Company Type */}
          <div>
            <label className="flex items-center gap-1.5 text-xs font-bold text-slate-700 uppercase tracking-wider mb-2">
              <Building2 className="w-3.5 h-3.5 text-brand-purple" />
              <span>2. Target Organization</span>
            </label>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
              {[
                { id: 'it-services', label: 'IT Services (TCS, Infy)' },
                { id: 'product-mnc', label: 'Product MNC (Amazon)' },
                { id: 'startup', label: 'Startup (Swiggy)' },
                { id: 'saas', label: 'SaaS (Zoho)' },
              ].map((opt) => (
                <button
                  key={opt.id}
                  onClick={() => setTargetOrg(opt.id as any)}
                  className={`px-3 py-2 text-xs font-medium rounded-xl border text-center transition-all ${
                    targetOrg === opt.id
                      ? 'bg-brand-purple text-white border-brand-purple shadow-xs font-semibold'
                      : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
                  }`}
                >
                  {opt.label}
                </button>
              ))}
            </div>
          </div>

          {/* Click 3: Primary Domain Strength */}
          <div>
            <label className="flex items-center gap-1.5 text-xs font-bold text-slate-700 uppercase tracking-wider mb-2">
              <Code2 className="w-3.5 h-3.5 text-brand-purple" />
              <span>3. Primary Strength</span>
            </label>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
              {[
                { id: 'web', label: 'Full Stack & APIs' },
                { id: 'cloud', label: 'Cloud & DevOps' },
                { id: 'data', label: 'Data & SQL' },
                { id: 'core', label: 'CS Algorithms' },
              ].map((opt) => (
                <button
                  key={opt.id}
                  onClick={() => setDomainStrength(opt.id as any)}
                  className={`px-3 py-2 text-xs font-medium rounded-xl border text-center transition-all ${
                    domainStrength === opt.id
                      ? 'bg-brand-purple text-white border-brand-purple shadow-xs font-semibold'
                      : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
                  }`}
                >
                  {opt.label}
                </button>
              ))}
            </div>
          </div>

          {/* Tailored Output Preview */}
          <div className="space-y-2 pt-2">
            <div className="flex items-center justify-between">
              <span className="text-xs font-bold text-slate-600 uppercase">
                Your Tailored Response
              </span>
              <span className="text-[11px] text-emerald-700 font-medium">Ready to speak</span>
            </div>
            <div className="bg-slate-50 p-4 rounded-2xl border border-slate-200 text-slate-800 text-sm leading-relaxed whitespace-pre-line max-h-52 overflow-y-auto">
              "{tailoredText}"
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="px-6 py-4 bg-slate-50 border-t border-slate-100 flex items-center justify-end gap-3">
          <button
            onClick={onClose}
            className="px-4 py-2 text-xs font-semibold text-slate-600 hover:text-slate-800"
          >
            Close
          </button>
          <button
            onClick={handleCopy}
            className="inline-flex items-center gap-1.5 px-5 py-2.5 rounded-xl text-xs font-bold text-white bg-brand-purple hover:bg-brand-purple-hover shadow-soft-purple transition-all"
          >
            {copied ? (
              <>
                <Check className="w-4 h-4 text-white" />
                <span>Copied Tailored Response!</span>
              </>
            ) : (
              <>
                <Copy className="w-4 h-4" />
                <span>Copy Tailored Response</span>
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
};
