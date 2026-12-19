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
      className="fixed bottom-4 left-4 right-4 z-50 max-w-4xl mx-auto rounded-2xl border border-brand-purple-border bg-white/95 backdrop-blur-md shadow-2xl p-4 sm:p-5 animate-slide-up"
    >
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div className="flex items-start gap-3">
          <div className="w-9 h-9 rounded-xl bg-purple-50 text-brand-purple flex items-center justify-center shrink-0 mt-0.5">
            <ShieldCheck className="w-5 h-5" />
          </div>
          <div className="space-y-1 text-xs">
            <div className="font-extrabold text-brand-navy">
              Your Privacy Matters (India DPDP Act Compliant)
            </div>
            <p className="text-slate-600 leading-relaxed">
              We do <strong>not</strong> collect your name, email, phone, or password. Essential storage only saves your theme and study progress. Optional anonymous search analytics helps us improve missing topics.{' '}
              <Link to="/privacy" className="text-brand-purple font-bold underline">
                Read DPDP Notice & Manage Data
              </Link>
              .
            </p>
          </div>
        </div>

        <div className="flex items-center gap-2 shrink-0">
          <button
            onClick={() => handleChoice('essential')}
            className="px-3.5 py-2 rounded-xl text-xs font-bold border border-slate-200 bg-slate-50 text-slate-700 hover:bg-slate-100 transition-colors"
          >
            Essential Only
          </button>
          <button
            onClick={() => handleChoice('accepted')}
            className="btn-cx-primary px-4 py-2 rounded-xl text-xs font-bold text-white"
          >
            Allow Analytics
          </button>
          <button
            onClick={() => handleChoice('essential')}
            aria-label="Dismiss"
            className="p-1.5 text-slate-400 hover:text-slate-600"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
};
