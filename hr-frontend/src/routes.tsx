import React, { Suspense, lazy } from 'react';
import { Routes, Route } from 'react-router-dom';
import { ErrorBoundary } from './components/common/ErrorBoundary';

const HomePage = lazy(() =>
  import('./pages/Home').then((m) => ({ default: m.HomePage }))
);
const QuestionDetailPage = lazy(() =>
  import('./pages/QuestionDetail').then((m) => ({ default: m.QuestionDetailPage }))
);
const RoleListPage = lazy(() =>
  import('./pages/RoleList').then((m) => ({ default: m.RoleListPage }))
);
const CompaniesHubPage = lazy(() =>
  import('./pages/CompaniesHub').then((m) => ({ default: m.CompaniesHubPage }))
);
const CompanyListPage = lazy(() =>
  import('./pages/CompanyList').then((m) => ({ default: m.CompanyListPage }))
);
const CommunicationAcademyPage = lazy(() =>
  import('./pages/CommunicationAcademy').then((m) => ({ default: m.CommunicationAcademyPage }))
);
const MockInterviewPage = lazy(() =>
  import('./pages/MockInterview').then((m) => ({ default: m.MockInterviewPage }))
);
const DashboardPage = lazy(() =>
  import('./pages/Dashboard').then((m) => ({ default: m.DashboardPage }))
);
const PrivacyDpdpPage = lazy(() =>
  import('./pages/PrivacyDpdp').then((m) => ({ default: m.PrivacyDpdpPage }))
);
const SearchResultsPage = lazy(() =>
  import('./pages/SearchResults').then((m) => ({ default: m.SearchResultsPage }))
);
const NotFoundPage = lazy(() =>
  import('./pages/NotFound').then((m) => ({ default: m.NotFoundPage }))
);

const PageLoader: React.FC = () => (
  <div className="max-w-6xl mx-auto px-4 py-24 text-center text-slate-400 animate-pulse">
    <div className="w-12 h-12 rounded-full border-2 border-brand-purple border-t-transparent animate-spin mx-auto mb-4" />
    <span className="text-xs font-semibold uppercase tracking-wider text-slate-500">
      Loading CodexPetra Interview Prep...
    </span>
  </div>
);

export const AppRoutes: React.FC = () => {
  return (
    <ErrorBoundary>
      <Suspense fallback={<PageLoader />}>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/questions/:slug" element={<QuestionDetailPage />} />
          <Route path="/roles/:slug" element={<RoleListPage />} />
          <Route path="/companies" element={<CompaniesHubPage />} />
          <Route path="/companies/:slug" element={<CompanyListPage />} />
          <Route path="/academy" element={<CommunicationAcademyPage />} />
          <Route path="/mock-interview" element={<MockInterviewPage />} />
          <Route path="/dashboard" element={<DashboardPage />} />
          <Route path="/privacy" element={<PrivacyDpdpPage />} />
          <Route path="/search" element={<SearchResultsPage />} />
          <Route path="*" element={<NotFoundPage />} />
        </Routes>
      </Suspense>
    </ErrorBoundary>
  );
};
