import React, { useState } from 'react';
import { ShieldCheck, Download, Trash2, CheckCircle2, Lock } from 'lucide-react';
import { api, hasDpdpAnalyticsConsent } from '../api/client';
import { SeoMeta } from '../components/seo/SeoMeta';

export const PrivacyDpdpPage: React.FC = () => {
  const [consent, setConsent] = useState<'accepted' | 'essential'>(
    hasDpdpAnalyticsConsent() ? 'accepted' : 'essential'
  );
  const [erasedMsg, setErasedMsg] = useState<string>('');
  const [exporting, setExporting] = useState(false);

  const handleToggleConsent = (next: 'accepted' | 'essential') => {
    localStorage.setItem('cx_dpdp_consent', next);
    setConsent(next);
  };

  const handleExport = async () => {
    setExporting(true);
    try {
      const data = await api.getProgress();
      const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'codexpetra-my-interview-data.json';
      a.click();
      URL.revokeObjectURL(url);
    } finally {
      setExporting(false);
    }
  };

  const handleErase = async () => {
    const res = await api.eraseProgress();
    setErasedMsg(`Erased ${res.deleted_records} server record(s) and cleared local browser data.`);
    setConsent('essential');
  };

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8 animate-fade-in">
      <SeoMeta
        title="Privacy Notice & DPDP Act Rights"
        description="CodexPetra Interview Preparation Portal DPDP Act 2023 compliance: data minimization, consent control, export, and right to erasure."
        canonicalPath="privacy"
      />

      <section className="rounded-3xl border border-brand-purple-border bg-gradient-to-r from-purple-50 via-white to-indigo-50 p-8 space-y-3">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-bold bg-brand-purple-light text-brand-purple">
          <ShieldCheck className="w-3.5 h-3.5" />
          <span>India DPDP Act, 2023 Compliant</span>
        </div>
        <h1 className="text-3xl font-extrabold text-brand-navy">
          Privacy Notice & Your Data Rights
        </h1>
        <p className="text-sm text-slate-600 leading-relaxed">
          CodexPetra follows strict <strong>Data Minimization</strong> and <strong>Purpose Limitation</strong>. You can use the entire portal without creating an account or sharing personal details.
        </p>
      </section>

      {/* What we collect & why */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div className="bg-white rounded-2xl border border-slate-200 p-6 space-y-2">
          <h2 className="text-sm font-extrabold text-brand-navy flex items-center gap-1.5">
            <Lock className="w-4 h-4 text-emerald-600" />
            <span>Zero Personal Identifiers (No PII)</span>
          </h2>
          <p className="text-xs text-slate-600 leading-relaxed">
            We do not collect names, emails, phone numbers, resumes, or passwords. Optional search telemetry stores only the search phrase and a one-way SHA-256 hash of the IP (never raw IPs).
          </p>
        </div>

        <div className="bg-white rounded-2xl border border-slate-200 p-6 space-y-2">
          <h2 className="text-sm font-extrabold text-brand-navy">Purpose Limitation</h2>
          <p className="text-xs text-slate-600 leading-relaxed">
            Your anonymous browser key (`cx_candidate_key`) is used solely to remember your bookmarked questions, mastered answers, and mock interview scores. We never sell or share data with third parties.
          </p>
        </div>
      </div>

      {/* Consent Control */}
      <div className="bg-white rounded-3xl border border-brand-purple-border p-6 space-y-4">
        <h2 className="text-base font-extrabold text-brand-navy">
          1. Manage Consent (Withdraw Anytime)
        </h2>
        <p className="text-xs text-slate-600">
          Current setting: <strong className="text-brand-purple">{consent === 'accepted' ? 'Essential + Optional Search Analytics' : 'Essential Storage Only'}</strong>
        </p>
        <div className="flex flex-wrap gap-3">
          <button
            onClick={() => handleToggleConsent('essential')}
            className={`px-4 py-2 rounded-xl text-xs font-bold border ${
              consent === 'essential'
                ? 'bg-brand-navy text-white border-brand-navy'
                : 'bg-slate-50 text-slate-700 border-slate-200'
            }`}
          >
            Essential Only (Withdraw Analytics Consent)
          </button>
          <button
            onClick={() => handleToggleConsent('accepted')}
            className={`px-4 py-2 rounded-xl text-xs font-bold border ${
              consent === 'accepted'
                ? 'bg-brand-purple text-white border-brand-purple'
                : 'bg-slate-50 text-slate-700 border-slate-200'
            }`}
          >
            Allow Anonymous Search Analytics
          </button>
        </div>
      </div>

      {/* Right to Access & Right to Erasure */}
      <div className="bg-white rounded-3xl border border-slate-200 p-6 space-y-4">
        <h2 className="text-base font-extrabold text-brand-navy">
          2. Right to Access & Right to Erasure (Delete My Data)
        </h2>
        <p className="text-xs text-slate-600">
          Under the DPDP Act, you can download a copy of your preparation data or permanently erase all your progress records from our database and your browser in one click.
        </p>

        <div className="flex flex-wrap gap-3">
          <button
            onClick={handleExport}
            disabled={exporting}
            className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-bold bg-slate-100 text-slate-800 hover:bg-slate-200"
          >
            <Download className="w-3.5 h-3.5" />
            <span>{exporting ? 'Exporting...' : 'Export My Data (JSON)'}</span>
          </button>

          <button
            onClick={handleErase}
            className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-bold bg-rose-600 text-white hover:bg-rose-700"
          >
            <Trash2 className="w-3.5 h-3.5" />
            <span>Erase All My Data</span>
          </button>
        </div>

        {erasedMsg && (
          <div className="p-3 rounded-xl bg-emerald-50 border border-emerald-200 text-xs font-semibold text-emerald-800 flex items-center gap-2">
            <CheckCircle2 className="w-4 h-4" />
            <span>{erasedMsg}</span>
          </div>
        )}
      </div>

      {/* Grievance Redressal */}
      <div className="bg-slate-50 rounded-2xl border border-slate-200 p-5 text-xs text-slate-600 space-y-1">
        <strong className="text-brand-navy block">Grievance Redressal (DPDP Act Section 13)</strong>
        <p>
          For any privacy questions, correction requests, or grievance redressal, contact the CodexPetra Data Protection contact via{' '}
          <a href="https://www.codexpetra.com" target="_blank" rel="noopener noreferrer" className="text-brand-purple underline font-semibold">
            codexpetra.com
          </a>.
        </p>
      </div>
    </div>
  );
};
