import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Play,
  Clock,
  CheckCircle2,
  RotateCcw,
  Eye,
  Mic,
  Award,
  AlertTriangle,
  ArrowRight,
} from 'lucide-react';
import { api } from '../api/client';
import { Company, QuestionDetail, Role } from '../api/types';
import { ConfettiCanvas } from '../components/common/ConfettiCanvas';
import { useSpeechSynthesis } from '../hooks/useSpeechSynthesis';
import { SeoMeta } from '../components/seo/SeoMeta';

const ROUNDS = [
  { id: '', label: 'Mixed All-Round Practice' },
  { id: 'hr', label: 'HR Interview' },
  { id: 'behavioral', label: 'Behavioral (STAR)' },
  { id: 'aptitude', label: 'Timed Aptitude' },
  { id: 'puzzle', label: 'Puzzles & Reasoning' },
  { id: 'technical', label: 'Technical Round' },
  { id: 'system_design', label: 'System Design' },
];

export const MockInterviewPage: React.FC = () => {
  const [companies, setCompanies] = useState<Company[]>([]);
  const [roles, setRoles] = useState<Role[]>([]);

  const [round, setRound] = useState('');
  const [company, setCompany] = useState('');
  const [role, setRole] = useState('');
  const [difficulty, setDifficulty] = useState('');
  const [limit, setLimit] = useState(5);

  const [sessionQuestions, setSessionQuestions] = useState<QuestionDetail[]>([]);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [showAnswer, setShowAnswer] = useState(false);
  const [ratings, setRatings] = useState<Record<number, number>>({});
  const [secondsLeft, setSecondsLeft] = useState(90);
  const [started, setStarted] = useState(false);
  const [finished, setFinished] = useState(false);
  const [loading, setLoading] = useState(false);
  const [celebrateCount, setCelebrateCount] = useState(0);

  const { speak, stop, isPlaying } = useSpeechSynthesis({ rate: 0.95 });

  useEffect(() => {
    Promise.all([api.getCompanies(), api.getRoles()]).then(([c, r]) => {
      setCompanies(c);
      setRoles(r);
    });
  }, []);

  useEffect(() => {
    if (!started || finished) return;
    const timer = setInterval(() => {
      setSecondsLeft((prev) => (prev > 0 ? prev - 1 : 0));
    }, 1000);
    return () => clearInterval(timer);
  }, [started, finished]);

  const startSession = async () => {
    setLoading(true);
    stop();
    try {
      const res = await api.getMockQuestions({
        round: round || undefined,
        company: company || undefined,
        role: role || undefined,
        difficulty: difficulty || undefined,
        limit,
      });
      setSessionQuestions(res.questions);
      setCurrentIdx(0);
      setShowAnswer(false);
      setRatings({});
      setSecondsLeft(round === 'aptitude' || round === 'puzzle' ? 120 : 90);
      setFinished(false);
      setStarted(true);
    } finally {
      setLoading(false);
    }
  };

  const currentQ = sessionQuestions[currentIdx];

  const handleRate = async (qId: number, score: number) => {
    setRatings((prev) => ({ ...prev, [qId]: score }));
    await api.saveProgress({
      question_id: qId,
      increment_attempt: true,
      confidence_rating: score,
      mock_score: score * 20,
      is_learned: score >= 4,
    });
  };

  const handleNext = () => {
    stop();
    if (currentIdx + 1 < sessionQuestions.length) {
      setCurrentIdx((i) => i + 1);
      setShowAnswer(false);
      setSecondsLeft(round === 'aptitude' || round === 'puzzle' ? 120 : 90);
    } else {
      setFinished(true);
      setCelebrateCount((c) => c + 1);
    }
  };

  const avgScore = (() => {
    const vals = Object.values(ratings);
    if (vals.length === 0) return 0;
    return Math.round((vals.reduce((a, b) => a + b, 0) / (vals.length * 5)) * 100);
  })();

  const weakTopics = sessionQuestions.filter((q) => (ratings[q.id] || 0) <= 3);

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8 animate-fade-in">
      <ConfettiCanvas trigger={celebrateCount} />
      <SeoMeta
        title="Mock Interviews & Timed Practice"
        description="Practice company-specific, HR, behavioral, technical, puzzle, and timed aptitude mock interviews with performance reports."
        canonicalPath="mock-interview"
      />

      <section className="rounded-3xl border border-brand-purple-border bg-gradient-to-r from-purple-50 via-white to-indigo-50 p-8 space-y-3">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-bold bg-brand-purple-light text-brand-purple border border-brand-purple-border">
          <Mic className="w-3.5 h-3.5" />
          <span>Mock Interview & Timed Challenge</span>
        </div>
        <h1 className="text-3xl font-extrabold text-brand-navy">
          Practice Under a <span className="text-cx-hero-gradient">Real Timer</span>
        </h1>
        <p className="text-sm text-slate-600 max-w-2xl">
          Pick a round, company, or role. Speak your answer aloud before revealing the sample, rate your confidence, and get a weak-topic report.
        </p>
      </section>

      {!started ? (
        <div className="bg-white rounded-3xl border border-brand-purple-border p-6 sm:p-8 space-y-6 shadow-sm">
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            <div className="space-y-1.5">
              <label className="text-xs font-bold text-slate-700">Interview Round</label>
              <select
                value={round}
                onChange={(e) => setRound(e.target.value)}
                className="w-full px-3 py-2.5 rounded-xl border border-slate-200 bg-white text-sm"
              >
                {ROUNDS.map((r) => (
                  <option key={r.id} value={r.id}>{r.label}</option>
                ))}
              </select>
            </div>

            <div className="space-y-1.5">
              <label className="text-xs font-bold text-slate-700">Company (Optional)</label>
              <select
                value={company}
                onChange={(e) => setCompany(e.target.value)}
                className="w-full px-3 py-2.5 rounded-xl border border-slate-200 bg-white text-sm"
              >
                <option value="">All Companies</option>
                {companies.map((c) => (
                  <option key={c.slug} value={c.slug}>{c.name}</option>
                ))}
              </select>
            </div>

            <div className="space-y-1.5">
              <label className="text-xs font-bold text-slate-700">Role (Optional)</label>
              <select
                value={role}
                onChange={(e) => setRole(e.target.value)}
                className="w-full px-3 py-2.5 rounded-xl border border-slate-200 bg-white text-sm"
              >
                <option value="">All Roles</option>
                {roles.map((r) => (
                  <option key={r.slug} value={r.slug}>{r.name}</option>
                ))}
              </select>
            </div>

            <div className="space-y-1.5">
              <label className="text-xs font-bold text-slate-700">Difficulty</label>
              <select
                value={difficulty}
                onChange={(e) => setDifficulty(e.target.value)}
                className="w-full px-3 py-2.5 rounded-xl border border-slate-200 bg-white text-sm"
              >
                <option value="">All Levels</option>
                <option value="easy">Easy</option>
                <option value="medium">Medium</option>
                <option value="hard">Hard</option>
              </select>
            </div>

            <div className="space-y-1.5">
              <label className="text-xs font-bold text-slate-700">Questions Count</label>
              <select
                value={limit}
                onChange={(e) => setLimit(Number(e.target.value))}
                className="w-full px-3 py-2.5 rounded-xl border border-slate-200 bg-white text-sm"
              >
                <option value={3}>3 Questions (Quick Sprint)</option>
                <option value={5}>5 Questions (Standard)</option>
                <option value={10}>10 Questions (Full Mock)</option>
              </select>
            </div>
          </div>

          <button
            onClick={startSession}
            disabled={loading}
            className="btn-cx-primary inline-flex items-center gap-2 px-6 py-3 rounded-xl text-sm font-bold text-white"
          >
            <Play className="w-4 h-4 fill-current" />
            <span>{loading ? 'Preparing Questions...' : 'Start Mock Session'}</span>
          </button>
        </div>
      ) : sessionQuestions.length === 0 ? (
        <div className="bg-white rounded-3xl border border-slate-200 p-10 text-center space-y-4">
          <p className="font-bold text-slate-800">No questions matched that exact filter combination.</p>
          <button
            onClick={() => setStarted(false)}
            className="px-4 py-2 rounded-xl text-xs font-bold bg-brand-purple text-white"
          >
            Adjust Filters
          </button>
        </div>
      ) : finished ? (
        <div className="bg-white rounded-3xl border border-emerald-200 p-8 space-y-6 animate-scale-in">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-slate-100 pb-6">
            <div className="space-y-1">
              <span className="inline-flex items-center gap-1.5 text-xs font-bold text-emerald-700 bg-emerald-50 px-3 py-1 rounded-full">
                <Award className="w-4 h-4" />
                <span>Mock Session Complete!</span>
              </span>
              <h2 className="text-2xl font-extrabold text-brand-navy pt-1">
                Performance Report
              </h2>
            </div>
            <div className="text-center px-6 py-3 rounded-2xl bg-purple-50 border border-purple-200">
              <div className="text-2xl font-extrabold text-brand-purple">{avgScore}%</div>
              <div className="text-[11px] font-semibold text-slate-500">Confidence Score</div>
            </div>
          </div>

          {weakTopics.length > 0 ? (
            <div className="space-y-3">
              <h3 className="text-sm font-bold text-amber-800 flex items-center gap-1.5">
                <AlertTriangle className="w-4 h-4" />
                <span>Topics to Review ({weakTopics.length})</span>
              </h3>
              <div className="space-y-2">
                {weakTopics.map((q) => (
                  <Link
                    key={q.id}
                    to={`/questions/${q.slug}`}
                    className="flex items-center justify-between p-3.5 rounded-xl bg-amber-50/60 border border-amber-200 hover:border-brand-purple text-xs font-semibold text-slate-800"
                  >
                    <span>{q.text}</span>
                    <ArrowRight className="w-4 h-4 text-brand-purple shrink-0" />
                  </Link>
                ))}
              </div>
            </div>
          ) : (
            <div className="p-4 rounded-2xl bg-emerald-50 border border-emerald-200 text-xs font-semibold text-emerald-800 flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4" />
              <span>Great job! You rated 4+ confidence on every question in this round.</span>
            </div>
          )}

          <div className="flex flex-wrap gap-3 pt-2">
            <button
              onClick={() => setStarted(false)}
              className="inline-flex items-center gap-1.5 px-5 py-2.5 rounded-xl text-xs font-bold bg-brand-purple text-white"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              <span>New Mock Session</span>
            </button>
            <Link
              to="/dashboard"
              className="inline-flex items-center gap-1.5 px-5 py-2.5 rounded-xl text-xs font-bold bg-slate-100 text-slate-700 hover:bg-slate-200"
            >
              <span>View My Dashboard</span>
            </Link>
          </div>
        </div>
      ) : (
        <div className="bg-white rounded-3xl border border-brand-purple-border p-6 sm:p-8 space-y-6 shadow-sm animate-slide-up">
          <div className="flex items-center justify-between border-b border-slate-100 pb-4">
            <span className="text-xs font-bold text-brand-purple bg-purple-50 px-3 py-1 rounded-full">
              Question {currentIdx + 1} of {sessionQuestions.length} • {currentQ.category.name}
            </span>
            <span
              className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold ${
                secondsLeft <= 15 ? 'bg-rose-50 text-rose-700' : 'bg-slate-100 text-slate-700'
              }`}
            >
              <Clock className="w-3.5 h-3.5" />
              <span>{Math.floor(secondsLeft / 60)}:{String(secondsLeft % 60).padStart(2, '0')}</span>
            </span>
          </div>

          <h2 className="text-xl sm:text-2xl font-extrabold text-brand-navy leading-snug">
            {currentQ.text}
          </h2>

          <div className="flex flex-wrap gap-2.5">
            <button
              onClick={() => setShowAnswer(!showAnswer)}
              className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-bold bg-purple-50 text-brand-purple border border-purple-200 hover:bg-purple-100"
            >
              <Eye className="w-3.5 h-3.5" />
              <span>{showAnswer ? 'Hide Sample Answer' : 'Reveal Sample Answer'}</span>
            </button>

            {currentQ.answer_versions[0] && (
              <button
                onClick={() => (isPlaying ? stop() : speak(currentQ.answer_versions[0].sample_response))}
                className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200"
              >
                <Mic className="w-3.5 h-3.5" />
                <span>{isPlaying ? 'Stop Audio' : 'Listen to Sample'}</span>
              </button>
            )}
          </div>

          {showAnswer && currentQ.answer_versions[0] && (
            <div className="p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-3 animate-fade-in">
              <div className="text-sm text-slate-800 whitespace-pre-line leading-relaxed">
                {currentQ.answer_versions[0].sample_response}
              </div>
              {currentQ.answer_versions[0].speaking_guidance && (
                <p className="text-xs text-brand-purple font-semibold">
                  💡 Tip: {currentQ.answer_versions[0].speaking_guidance}
                </p>
              )}
            </div>
          )}

          {/* Self Confidence Rating */}
          <div className="pt-4 border-t border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="space-y-1.5">
              <span className="text-xs font-bold text-slate-600 block">Rate your answer confidence (1–5):</span>
              <div className="flex gap-2">
                {[1, 2, 3, 4, 5].map((star) => (
                  <button
                    key={star}
                    onClick={() => handleRate(currentQ.id, star)}
                    className={`w-9 h-9 rounded-xl text-xs font-extrabold border transition-all ${
                      ratings[currentQ.id] === star
                        ? 'bg-brand-purple text-white border-brand-purple scale-105'
                        : 'bg-white text-slate-700 border-slate-200 hover:border-brand-purple'
                    }`}
                  >
                    {star}
                  </button>
                ))}
              </div>
            </div>

            <button
              onClick={handleNext}
              className="btn-cx-primary inline-flex items-center gap-2 px-5 py-2.5 rounded-xl text-xs font-bold text-white self-start sm:self-end"
            >
              <span>{currentIdx + 1 < sessionQuestions.length ? 'Next Question' : 'Finish & See Report'}</span>
              <ArrowRight className="w-4 h-4" />
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
