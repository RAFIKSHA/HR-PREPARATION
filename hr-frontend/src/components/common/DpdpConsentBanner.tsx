import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { ShieldCheck, X } from 'lucide-react';

export const DpdpConsentBanner: React.FC = () => {
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const choice = localStorage.getItem('cx_dpdp_consent');
    if (!choice) {
      setVisible(true);
    }
  }, []);

  const handleChoice = (status: 'accepted' | 'essential') => {
    localStorage.setItem('cx_dpdp_consent', status);
    setVisible(false);
  };

  if (!visible) return null;

  return (
    <div
      role="dialog"
      aria-label="DPDP Privacy Consent"
      className="fixed bottom-0 left-0 right-0 z-50 border-t border-brand-purple-border bg-white/95 backdrop-blur-md shadow-[0_-4px_20px_rgba(15,23,42,0.08)] px-3 py-2 sm:px-4 sm:py-2.5 animate-slide-up"
    >
      <div className="max-w-7xl mx-auto flex flex-col sm:flex-row sm:items-center justify-between gap-2 sm:gap-4">
        <div className="flex items-center gap-2 min-w-0">
          <ShieldCheck className="w-4 h-4 text-brand-purple shrink-0" />
          <p className="text-[11px] sm:text-xs text-slate-600 leading-snug truncate sm:whitespace-normal">
            <strong className="text-brand-navy">DPDP Compliant:</strong> No login or personal data collected — essential storage only saves theme &amp; progress.{' '}
            <Link to="/privacy" className="text-brand-purple font-semibold underline hover:no-underline">
              Privacy Notice
            </Link>
          </p>
        </div>

        <div className="flex items-center gap-1.5 shrink-0 self-end sm:self-auto">
          <button
            onClick={() => handleChoice('essential')}
            className="px-2.5 py-1 rounded-lg text-[11px] font-semibold border border-slate-200 bg-slate-50 text-slate-700 hover:bg-slate-100 transition-colors"
          >
            Essential Only
          </button>
          <button
            onClick={() => handleChoice('accepted')}
            className="btn-cx-primary px-3 py-1 rounded-lg text-[11px] font-semibold text-white"
          >
            Allow Analytics
          </button>
          <button
            onClick={() => handleChoice('essential')}
            aria-label="Dismiss"
            className="p-1 text-slate-400 hover:text-slate-600"
          >
            <X className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>
    </div>
  );
};
