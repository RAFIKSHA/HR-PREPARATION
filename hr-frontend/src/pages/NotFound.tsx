import React from 'react';
import { Link } from 'react-router-dom';
import { Home, Search } from 'lucide-react';
import { SeoMeta } from '../components/seo/SeoMeta';

export const NotFoundPage: React.FC = () => {
  return (
    <div className="max-w-2xl mx-auto px-4 py-24 text-center space-y-6">
      <SeoMeta title="Page Not Found" description="The requested interview preparation page does not exist." />

      <div className="w-16 h-16 rounded-2xl bg-brand-purple-light flex items-center justify-center text-brand-purple font-extrabold text-2xl mx-auto">
        404
      </div>

      <div className="space-y-2">
        <h1 className="text-2xl font-extrabold text-brand-navy">
          Question or Page Not Found
        </h1>
        <p className="text-sm text-slate-500 max-w-md mx-auto">
          We couldn't find the page you were looking for. It may have been moved, renamed, or is still in editorial review.
        </p>
      </div>

      <div className="flex items-center justify-center gap-3 pt-4">
        <Link
          to="/"
          className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold text-white bg-brand-purple hover:bg-brand-purple-hover shadow-soft-purple transition-all"
        >
          <Home className="w-4 h-4" />
          <span>Return Home</span>
        </Link>
        <Link
          to="/search"
          className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 transition-colors"
        >
          <Search className="w-4 h-4" />
          <span>Search Questions</span>
        </Link>
      </div>
    </div>
  );
};
