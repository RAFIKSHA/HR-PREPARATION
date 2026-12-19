import React, { useState, useEffect, useMemo } from 'react';
import { useParams, Link } from 'react-router-dom';
import { api } from '../api/client';
import { QuestionDetail, AnswerProfileType, AnswerVersion } from '../api/types';
import { AnswerVersionsTabs } from '../components/question/AnswerVersions';
import { PersonalizeModal } from '../components/question/PersonalizeModal';
import { RelatedQuestions } from '../components/question/RelatedQuestions';
import { SeoMeta } from '../components/seo/SeoMeta';
import { FaqSchema } from '../components/seo/FaqSchema';
import { Card } from '../components/common/Card';
import { ConfettiCanvas } from '../components/common/ConfettiCanvas';
import { useClipboard } from '../hooks/useClipboard';
import { useSpeechSynthesis } from '../hooks/useSpeechSynthesis';
import {
  Briefcase,
  Bookmark,
  Share2,
  Check,
  Copy,
  Volume2,
  Zap,
  Wand2,
  Sparkles,
  Clock,
  FileText,
  Lightbulb,
  AlertCircle,
  Pencil,
  Mic,
  Activity,
  BarChart3,
  Trophy,
  ArrowRight,
  Layers,
  ChevronRight,
  Home,
  CheckCircle2,
  Award,
  MessageSquareQuote,
} from 'lucide-react';

export const QuestionDetailPage: React.FC = () => {
  const { slug } = useParams<{ slug: string }>();
  const [question, setQuestion] = useState<QuestionDetail | null>(null);
  const [activeProfile, setActiveProfile] = useState<AnswerProfileType>('fresher');
  const [loading, setLoading] = useState(true);
  const [personalizeOpen, setPersonalizeOpen] = useState(false);
  const [saved, setSaved] = useState(false);
  const [shared, setShared] = useState(false);
  const [mastered, setMastered] = useState(false);
  const [celebrateCount, setCelebrateCount] = useState(0);

  const handleCelebrate = async () => {
    setMastered(true);
    setCelebrateCount((c) => c + 1);
    if (question) {
      await api.saveProgress({
        question_id: question.id,
        is_learned: true,
        increment_attempt: true,
        confidence_rating: 5,
      });
    }
  };

  const handleToggleSave = async () => {
    const next = !saved;
    setSaved(next);
    if (question) {
      await api.saveProgress({
        question_id: question.id,
        is_bookmarked: next,
      });
    }
  };

  // Reusable optimized hooks
  const { copied, copy } = useClipboard({ timeout: 2000 });
  const { speak, stop, isPlaying } = useSpeechSynthesis({ rate: 0.95 });

  useEffect(() => {
    let isMounted = true;

    async function loadDetail() {
      if (!slug) return;
      setLoading(true);
      try {
        const data = await api.getQuestionDetail(slug);
        if (isMounted) {
          setQuestion(data);
          if (data.answer_versions.length > 0) {
            setActiveProfile(data.answer_versions[0].profile);
          }
        }
      } catch (e) {
        console.error('Failed to load question detail:', e);
      } finally {
        if (isMounted) {
          setLoading(false);
        }
      }
    }

    loadDetail();

    return () => {
      isMounted = false;
      stop(); // Stop audio if user navigates away
    };
  }, [slug, stop]);

  const handleShare = () => {
    if (navigator.share) {
      navigator.share({
        title: question?.text,
        url: window.location.href,
      }).catch(() => {});
    } else {
      copy(window.location.href);
      setShared(true);
      setTimeout(() => setShared(false), 2000);
    }
  };

  // Performance optimizations: Memoized values
  const availableProfiles = useMemo(() => {
    return question ? question.answer_versions.map((v: AnswerVersion) => v.profile) : [];
  }, [question]);

  const currentVersion = useMemo(() => {
    if (!question || question.answer_versions.length === 0) return null;
    return (
      question.answer_versions.find((v: AnswerVersion) => v.profile === activeProfile) ||
      question.answer_versions[0]
    );
  }, [question, activeProfile]);

  const wordCount = useMemo(() => {
    if (!currentVersion?.sample_response) return 0;
    return currentVersion.sample_response.split(/\s+/).filter(Boolean).length;
  }, [currentVersion]);

  const estimatedMinutes = useMemo(() => {
    const estimatedSeconds = Math.max(30, Math.round((wordCount / 125) * 60));
    return Math.max(1, Math.round(estimatedSeconds / 60));
  }, [wordCount]);

  const questionNumberFormatted = useMemo(() => {
    return question ? `#${String(question.id).padStart(3, '0')}` : '#001';
  }, [question]);

  if (loading) {
    return (
      <div className="max-w-6xl mx-auto px-4 py-24 text-center text-slate-400 animate-pulse">
        Loading interview question...
      </div>
    );
  }

  if (!question || !currentVersion) {
    return (
      <div className="max-w-4xl mx-auto px-4 py-20 text-center space-y-4">
        <h2 className="text-xl font-bold text-slate-800">Question Not Found</h2>
        <p className="text-xs text-slate-500">
          The requested interview question could not be found or has not been published yet.
        </p>
        <Link
          to="/"
          className="inline-flex items-center px-4 py-2 rounded-xl text-xs font-bold text-white bg-brand-purple hover:bg-brand-purple-hover transition-colors"
        >
          Browse All Questions
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8 animate-fade-in">
      <ConfettiCanvas trigger={celebrateCount} />
      <SeoMeta
        title={question.text}
        description={`Master the HR interview question: "${question.text}". Includes realistic spoken answers for Fresher, Experienced, Technical, Simple English, Professional, and Internship.`}
        canonicalPath={`questions/${question.slug}`}
        type="article"
      />
      <FaqSchema question={question} />

      {/* Breadcrumb Navigation */}
      <nav className="flex items-center gap-1.5 text-xs text-slate-500">
        <Link to="/" className="hover:text-brand-purple flex items-center gap-1 transition-colors">
          <Home className="w-3.5 h-3.5" />
          <span>Home</span>
        </Link>
        <ChevronRight className="w-3.5 h-3.5 text-slate-400" />
        <Link
          to={`/?category=${question.category.slug}`}
          className="hover:text-brand-purple transition-colors font-medium"
        >
          {question.category.name}
        </Link>
        <ChevronRight className="w-3.5 h-3.5 text-slate-400" />
        <span className="text-slate-800 font-semibold truncate max-w-xs sm:max-w-md">
          {question.text}
        </span>
      </nav>

      {/* 1. TOP QUESTION HERO CARD */}
      <Card variant="gradient" className="relative overflow-hidden p-6 sm:p-8 md:p-10">
        <div className="relative z-10 flex flex-col lg:flex-row items-start lg:items-center justify-between gap-6">
          <div className="space-y-4 max-w-3xl">
            {/* Top Tag Pills */}
            <div className="flex flex-wrap items-center gap-2.5">
              <span className="px-3 py-1 rounded-full text-xs font-bold bg-purple-200/80 text-purple-900 border border-purple-300/60 shadow-2xs">
                Question {questionNumberFormatted}
              </span>

              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-white/90 text-slate-700 border border-slate-200/80 shadow-2xs">
                <Briefcase className="w-3.5 h-3.5 text-slate-500" />
                <span>{question.category.name}</span>
              </span>

              {question.company && (
                <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-white/90 text-brand-purple border border-purple-200 shadow-2xs">
                  <span>{question.company.name}</span>
                </span>
              )}

              <span className="inline-flex items-center gap-1 px-3 py-1 rounded-full text-xs font-bold bg-amber-50 text-amber-800 border border-amber-200 shadow-2xs">
                <span className="w-1.5 h-1.5 rounded-full bg-amber-500 animate-pulse" />
                <span>Medium Difficulty</span>
              </span>

              {question.is_star_method && (
                <span className="inline-flex items-center gap-1 px-3 py-1 rounded-full text-xs font-bold bg-indigo-50 text-indigo-700 border border-indigo-200 shadow-2xs">
                  <Layers className="w-3.5 h-3.5 text-indigo-600" />
                  <span>STAR Method</span>
                </span>
              )}
            </div>

            {/* Big Question Heading */}
            <h1 className="text-2xl sm:text-3xl md:text-4xl font-extrabold text-brand-navy tracking-tight leading-snug">
              {question.text}
            </h1>

            {/* Deduplication: Common across N companies */}
            {question.mapped_companies && question.mapped_companies.length > 0 && (
              <div className="flex flex-wrap items-center gap-1.5 pt-1">
                <span className="text-[11px] font-bold text-slate-600 mr-1">
                  {question.mapped_companies.length > 1
                    ? `Common across ${question.mapped_companies.length} companies:`
                    : 'Reported for:'}
                </span>
                {question.mapped_companies.slice(0, 8).map((mc) => (
                  <Link
                    key={mc.slug}
                    to={`/companies/${mc.slug}`}
                    className="px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-white/90 text-brand-purple border border-purple-200 hover:bg-purple-100 transition-colors"
                  >
                    {mc.name}
                  </Link>
                ))}
              </div>
            )}
          </div>

          {/* Top Right Actions (Save & Share) */}
          <div className="flex items-center gap-2.5 self-start lg:self-center shrink-0">
            <button
              onClick={handleToggleSave}
              className={`inline-flex items-center gap-1.5 px-4 py-2 rounded-full text-xs font-bold transition-all border shadow-2xs ${
                saved
                  ? 'bg-purple-600 text-white border-purple-600 shadow-xs'
                  : 'bg-white/90 text-slate-700 hover:text-brand-navy hover:bg-white border-slate-200/90'
              }`}
            >
              <Bookmark className={`w-3.5 h-3.5 ${saved ? 'fill-current' : ''}`} />
              <span>{saved ? 'Saved' : 'Save'}</span>
            </button>

            <button
              onClick={handleShare}
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full text-xs font-bold bg-white/90 text-slate-700 hover:text-brand-navy hover:bg-white border border-slate-200/90 shadow-2xs transition-all"
            >
              {shared ? (
                <>
                  <Check className="w-3.5 h-3.5 text-emerald-600" />
                  <span className="text-emerald-700">Link Copied</span>
                </>
              ) : (
                <>
                  <Share2 className="w-3.5 h-3.5 text-slate-500" />
                  <span>Share</span>
                </>
              )}
            </button>
          </div>
        </div>

        {/* Decorative Background Glow */}
        <div className="absolute -right-16 -bottom-16 w-64 h-64 rounded-full bg-purple-300/20 blur-3xl pointer-events-none" />
      </Card>

      {/* 2. PROFILE TABS SWITCHER */}
      <section className="space-y-2">
        <AnswerVersionsTabs
          availableProfiles={availableProfiles}
          activeProfile={activeProfile}
          onSelectProfile={setActiveProfile}
        />
      </section>

      {/* 3. MAIN 2-COLUMN SPLIT LAYOUT */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* LEFT COLUMN: SAMPLE ANSWER & PRACTICE BANNER (col-span-7) */}
        <div className="lg:col-span-7 space-y-6">
          {/* Sample Answer Card */}
          <Card variant="default" className="p-6 sm:p-7 space-y-6">
            {/* Header: Sample Answer Pill + Metrics */}
            <div className="flex flex-wrap items-center justify-between gap-3 pb-4 border-b border-slate-100">
              <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold bg-purple-100 text-brand-purple border border-purple-200/70">
                <Sparkles className="w-3.5 h-3.5 text-brand-purple" />
                <span>Sample Answer</span>
              </div>

              <div className="flex items-center gap-3 text-xs text-slate-500 font-medium">
                <div className="flex items-center gap-1">
                  <FileText className="w-3.5 h-3.5 text-slate-400" />
                  <span>≈ {wordCount} Words</span>
                </div>
                <span>•</span>
                <div className="flex items-center gap-1">
                  <Clock className="w-3.5 h-3.5 text-slate-400" />
                  <span>≈ {estimatedMinutes} min read</span>
                </div>
              </div>
            </div>

            {/* Spoken Response Body with Crisp Bullet Points */}
            <div className="text-slate-800 text-base sm:text-lg leading-relaxed whitespace-pre-line font-normal selection:bg-brand-purple-light selection:text-brand-purple">
              {currentVersion.sample_response}
            </div>

            {/* Action Buttons Toolbar */}
            <div className="flex flex-wrap items-center gap-2.5 pt-2 border-t border-slate-100">
              {/* 1. Copy Answer */}
              <button
                onClick={() => copy(currentVersion.sample_response)}
                className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-bold text-white bg-brand-purple hover:bg-brand-purple-hover shadow-soft-purple transition-all"
              >
                {copied ? (
                  <>
                    <Check className="w-3.5 h-3.5 text-emerald-300" />
                    <span>Copied!</span>
                  </>
                ) : (
                  <>
                    <Copy className="w-3.5 h-3.5" />
                    <span>Copy Answer</span>
                  </>
                )}
              </button>

              {/* 2. Listen to Answer (Text-to-Speech) */}
              <button
                onClick={() => (isPlaying ? stop() : speak(currentVersion.sample_response))}
                className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-semibold text-brand-purple bg-purple-50 hover:bg-purple-100 border border-purple-200/80 transition-colors"
              >
                <Volume2 className={`w-3.5 h-3.5 ${isPlaying ? 'animate-pulse text-indigo-600' : ''}`} />
                <span>{isPlaying ? 'Stop Listening' : 'Listen to Answer'}</span>
              </button>

              {/* 3. Practice This Answer */}
              <button
                onClick={() => {
                  const element = document.getElementById('practice-banner');
                  element?.scrollIntoView({ behavior: 'smooth' });
                }}
                className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-semibold text-brand-purple bg-purple-50 hover:bg-purple-100 border border-purple-200/80 transition-colors"
              >
                <Zap className="w-3.5 h-3.5 text-amber-500 fill-amber-500" />
                <span>Practice This Answer</span>
              </button>

              {/* 4. Tailor / Personalize */}
              <button
                onClick={() => setPersonalizeOpen(true)}
                className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 border border-slate-200 transition-colors ml-auto"
              >
                <Wand2 className="w-3.5 h-3.5 text-brand-purple" />
                <span>Tailor to Me</span>
              </button>
            </div>
          </Card>

          {/* HOW TO TALK & DELIVER: THE ART, METHOD & CONFIDENCE */}
          <Card variant="default" className="p-6 space-y-4 animate-slide-up border-indigo-200/70">
            <div className="flex flex-wrap items-center justify-between gap-2 pb-3 border-b border-slate-100">
              <div className="flex items-center gap-2 text-brand-navy font-extrabold text-sm">
                <MessageSquareQuote className="w-4 h-4 text-brand-purple" />
                <span>How to Talk & Deliver — The Art & Method</span>
              </div>
              <span className="px-2.5 py-1 rounded-full text-[11px] font-bold bg-indigo-50 text-indigo-700 border border-indigo-200">
                {question.is_star_method
                  ? 'Method: STAR (Situation → Task → Action → Result)'
                  : question.category.slug === 'puzzles-analytical-riddles'
                  ? 'Method: Think Aloud (Restate → Steps → Check)'
                  : question.category.slug === 'critical-engineering-judgment'
                  ? 'Method: CDC (Clarify → Decide → Communicate)'
                  : 'Method: Direct + Proof (Point → Example → Takeaway)'}
              </span>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
              <div className="p-3.5 rounded-2xl bg-slate-50 border border-slate-200/70 space-y-1">
                <span className="font-bold text-brand-navy block">🗣️ How to Talk (Pacing & Tone)</span>
                <p className="text-slate-600 leading-relaxed">
                  Speak slowly (~125 WPM), pause 1 second after each bullet point, and finish in 45–75 seconds.
                </p>
              </div>
              <div className="p-3.5 rounded-2xl bg-slate-50 border border-slate-200/70 space-y-1">
                <span className="font-bold text-brand-navy block">💪 Confidence & Art</span>
                <p className="text-slate-600 leading-relaxed">
                  Use plain words you naturally say. Smile, keep steady eye contact, and sound like a real conversation—not a memorized script.
                </p>
              </div>
            </div>

            {currentVersion.key_points && currentVersion.key_points.length > 0 && (
              <div className="pt-1 flex flex-wrap items-center gap-2">
                <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500">
                  Keywords to Hit:
                </span>
                {currentVersion.key_points.map((kw, i) => (
                  <span
                    key={i}
                    className="px-2.5 py-1 rounded-lg text-[11px] font-semibold bg-purple-50 text-brand-purple border border-purple-200/70"
                  >
                    {kw}
                  </span>
                ))}
              </div>
            )}
          </Card>

          {/* STAR Method Breakdown (if applicable) */}
          {question.is_star_method && (currentVersion.situation || currentVersion.action) && (
            <div className="rounded-3xl border border-amber-200/80 bg-amber-50/40 p-6 space-y-4 shadow-2xs">
              <div className="flex items-center gap-2 text-amber-900 font-bold text-sm">
                <Layers className="w-4 h-4 text-amber-600" />
                <span>The STAR Method Framework</span>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs sm:text-sm">
                {currentVersion.situation && (
                  <div className="bg-white/90 p-3.5 rounded-2xl border border-amber-200/60 shadow-2xs">
                    <span className="block text-[11px] font-bold text-amber-800 uppercase tracking-wide mb-1">
                      S - Situation
                    </span>
                    <p className="text-slate-700 leading-relaxed text-xs">{currentVersion.situation}</p>
                  </div>
                )}
                {currentVersion.task && (
                  <div className="bg-white/90 p-3.5 rounded-2xl border border-amber-200/60 shadow-2xs">
                    <span className="block text-[11px] font-bold text-amber-800 uppercase tracking-wide mb-1">
                      T - Task
                    </span>
                    <p className="text-slate-700 leading-relaxed text-xs">{currentVersion.task}</p>
                  </div>
                )}
                {currentVersion.action && (
                  <div className="bg-white/90 p-3.5 rounded-2xl border border-amber-200/60 shadow-2xs">
                    <span className="block text-[11px] font-bold text-amber-800 uppercase tracking-wide mb-1">
                      A - Action Taken
                    </span>
                    <p className="text-slate-700 leading-relaxed text-xs">{currentVersion.action}</p>
                  </div>
                )}
                {currentVersion.result && (
                  <div className="bg-white/90 p-3.5 rounded-2xl border border-amber-200/60 shadow-2xs">
                    <span className="block text-[11px] font-bold text-amber-800 uppercase tracking-wide mb-1">
                      R - Result
                    </span>
                    <p className="text-slate-700 leading-relaxed text-xs">{currentVersion.result}</p>
                  </div>
                )}
              </div>
            </div>
          )}

          {/* "Practice Your Answer" AI Mock Interview Preview Banner */}
          <div
            id="practice-banner"
            className="relative overflow-hidden rounded-3xl bg-gradient-to-r from-[#2A0E61] via-[#4C1D95] to-[#6D28D9] p-6 sm:p-7 text-white shadow-lg space-y-4"
          >
            <div className="relative z-10 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-6">
              {/* Left: Glowing Mic & Pitch */}
              <div className="flex items-center gap-4">
                <div className="w-12 h-12 rounded-2xl bg-white/10 backdrop-blur border border-white/20 flex items-center justify-center shrink-0 shadow-inner">
                  <Mic className="w-6 h-6 text-white animate-pulse" />
                </div>
                <div>
                  <h3 className="text-base sm:text-lg font-extrabold tracking-tight">Practice Your Answer</h3>
                  <p className="text-xs text-purple-200 leading-snug">
                    Record your spoken response and evaluate fluency, speed, and confidence.
                  </p>
                </div>
              </div>

              {/* Action Buttons */}
              <div className="flex flex-wrap items-center gap-2.5 shrink-0">
                <button
                  onClick={() => (isPlaying ? stop() : speak(currentVersion.sample_response))}
                  className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl text-xs font-bold text-brand-navy bg-white hover:bg-slate-100 transition-all shadow-md hover:scale-102"
                >
                  <Mic className="w-3.5 h-3.5 text-brand-purple" />
                  <span>{isPlaying ? 'Stop Audio' : 'Listen & Rehearse'}</span>
                </button>

                <button
                  onClick={handleCelebrate}
                  className={`inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl text-xs font-bold transition-all shadow-md ${
                    mastered
                      ? 'bg-emerald-500 text-white hover:bg-emerald-600 animate-scale-in'
                      : 'bg-white/15 text-white hover:bg-white/25 border border-white/25'
                  }`}
                >
                  {mastered ? (
                    <>
                      <CheckCircle2 className="w-3.5 h-3.5" />
                      <span>Mastered! Celebrate 🎉</span>
                    </>
                  ) : (
                    <>
                      <Award className="w-3.5 h-3.5 text-amber-300" />
                      <span>Mark Mastered</span>
                    </>
                  )}
                </button>
              </div>
            </div>

            {/* Score Metric Badges */}
            <div className="relative z-10 grid grid-cols-3 gap-3 pt-3 border-t border-white/10 text-center">
              <div className="bg-white/5 rounded-xl p-2 border border-white/10">
                <div className="flex items-center justify-center gap-1 text-[11px] text-purple-200 font-semibold mb-0.5">
                  <Activity className="w-3 h-3 text-cyan-300" />
                  <span>Pacing</span>
                </div>
                <span className="text-xs font-bold text-white">~125 WPM</span>
              </div>

              <div className="bg-white/5 rounded-xl p-2 border border-white/10">
                <div className="flex items-center justify-center gap-1 text-[11px] text-purple-200 font-semibold mb-0.5">
                  <BarChart3 className="w-3 h-3 text-amber-300" />
                  <span>Clarity</span>
                </div>
                <span className="text-xs font-bold text-white">High Impact</span>
              </div>

              <div className="bg-white/5 rounded-xl p-2 border border-white/10">
                <div className="flex items-center justify-center gap-1 text-[11px] text-purple-200 font-semibold mb-0.5">
                  <Trophy className="w-3 h-3 text-emerald-300" />
                  <span>Tone</span>
                </div>
                <span className="text-xs font-bold text-white">Conversational</span>
              </div>
            </div>

            {/* Background Glow Ring */}
            <div className="absolute -left-12 -bottom-12 w-48 h-48 rounded-full bg-purple-500/20 blur-2xl pointer-events-none" />
          </div>
        </div>

        {/* RIGHT COLUMN: 4 THEMED CARDS STACK (col-span-5) */}
        <div className="lg:col-span-5 space-y-4">
          {/* Card 1: Key Points to Mention (Emerald Green Theme) */}
          {currentVersion.key_points && currentVersion.key_points.length > 0 && (
            <div className="bg-white rounded-3xl border border-emerald-100 p-5 sm:p-6 space-y-3.5 shadow-2xs">
              <div className="flex items-center gap-2 text-emerald-700 font-extrabold text-sm tracking-tight">
                <Lightbulb className="w-4 h-4 text-emerald-600" />
                <span>Key Points to Mention</span>
              </div>

              <div className="space-y-2.5">
                {currentVersion.key_points.map((point, idx) => (
                  <div key={idx} className="flex items-start gap-2.5 text-xs sm:text-sm text-slate-700">
                    <span className="w-5 h-5 rounded-full bg-emerald-100 text-emerald-800 font-bold text-[11px] flex items-center justify-center shrink-0 mt-0.5">
                      {idx + 1}
                    </span>
                    <span className="leading-snug">{point}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Card 2: Why This Response Works (Purple Theme) */}
          {currentVersion.why_it_works && (
            <div className="bg-purple-50/50 rounded-3xl border border-purple-200/80 p-5 sm:p-6 space-y-2.5 shadow-2xs">
              <div className="flex items-center gap-2 text-brand-purple font-extrabold text-sm tracking-tight">
                <Sparkles className="w-4 h-4 text-brand-purple" />
                <span>Why This Response Works</span>
              </div>
              <p className="text-xs sm:text-sm text-slate-700 leading-relaxed font-normal">
                {currentVersion.why_it_works}
              </p>
            </div>
          )}

          {/* Card 3: Common Mistakes to Avoid (Rose/Red Theme) */}
          {currentVersion.common_mistakes && currentVersion.common_mistakes.length > 0 && (
            <div className="bg-rose-50/50 rounded-3xl border border-rose-200 p-5 sm:p-6 space-y-3 shadow-2xs">
              <div className="flex items-center gap-2 text-rose-800 font-extrabold text-sm tracking-tight">
                <AlertCircle className="w-4 h-4 text-rose-600" />
                <span>Common Mistakes to Avoid</span>
              </div>
              <ul className="space-y-2 text-xs sm:text-sm text-rose-900">
                {currentVersion.common_mistakes.map((mistake, idx) => (
                  <li key={idx} className="flex items-start gap-2">
                    <span className="text-rose-500 font-extrabold shrink-0">✕</span>
                    <span className="leading-snug">{mistake}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Card 4: How to Personalize This Answer (Cyan/Blue Theme) */}
          {currentVersion.personalization_tips && (
            <div className="bg-blue-50/40 rounded-3xl border border-blue-200/80 p-5 sm:p-6 space-y-2.5 shadow-2xs">
              <div className="flex items-center gap-2 text-blue-800 font-extrabold text-sm tracking-tight">
                <Pencil className="w-4 h-4 text-blue-600" />
                <span>How to Personalize This Answer</span>
              </div>
              <p className="text-xs sm:text-sm text-slate-700 leading-relaxed">
                {currentVersion.personalization_tips}
              </p>
            </div>
          )}

          {/* Card 5: Faster Approach (for Puzzles / Aptitude) */}
          {currentVersion.faster_approach && (
            <div className="bg-amber-50/50 rounded-3xl border border-amber-200 p-5 sm:p-6 space-y-2 shadow-2xs">
              <div className="flex items-center gap-2 text-amber-900 font-extrabold text-sm tracking-tight">
                <Zap className="w-4 h-4 text-amber-600" />
                <span>Faster Shortcut Approach</span>
              </div>
              <p className="text-xs sm:text-sm text-amber-900 leading-relaxed">
                {currentVersion.faster_approach}
              </p>
            </div>
          )}

          {/* Card 6: Likely Follow-Up Questions */}
          {currentVersion.follow_up_questions && currentVersion.follow_up_questions.length > 0 && (
            <div className="bg-white rounded-3xl border border-slate-200 p-5 sm:p-6 space-y-2.5 shadow-2xs">
              <div className="text-brand-navy font-extrabold text-sm">
                Likely Follow-Up Questions
              </div>
              <ul className="space-y-1.5 text-xs text-slate-700">
                {currentVersion.follow_up_questions.map((fq, idx) => (
                  <li key={idx}>• {fq}</li>
                ))}
              </ul>
            </div>
          )}

          {/* Provenance & Verification */}
          <div className="bg-slate-50 rounded-2xl border border-slate-200/80 p-4 text-[11px] text-slate-500 space-y-1.5">
            <div className="flex items-center justify-between font-semibold text-slate-700">
              <span>Source & Verification</span>
              {question.last_verified && <span>Verified: {question.last_verified}</span>}
            </div>
            <div>
              Type: <strong className="capitalize">{(question.question_type || 'industry_practice').replace('_', ' ')}</strong>
              {question.interview_round && <> • Round: <strong className="uppercase">{question.interview_round}</strong></>}
            </div>
            {question.sources && question.sources.length > 0 && (
              <div className="flex flex-wrap gap-2 pt-1">
                {question.sources.map((src) => (
                  <a
                    key={src.id}
                    href={src.source_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-brand-purple hover:underline font-medium"
                  >
                    {src.source_name} ({src.reliability_label})
                  </a>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>

      {/* 4. BOTTOM SECTION: RELATED HR INTERVIEW QUESTIONS */}
      {question.related_questions && question.related_questions.length > 0 && (
        <section className="pt-6">
          <RelatedQuestions questions={question.related_questions} />
        </section>
      )}

      {/* Interactive Personalize Modal */}
      {currentVersion && (
        <PersonalizeModal
          isOpen={personalizeOpen}
          onClose={() => setPersonalizeOpen(false)}
          version={currentVersion}
        />
      )}
    </div>
  );
};
