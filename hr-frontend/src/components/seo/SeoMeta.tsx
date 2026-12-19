import React, { useEffect } from 'react';

interface SeoMetaProps {
  title: string;
  description: string;
  canonicalPath?: string;
  type?: 'website' | 'article';
}

export const SeoMeta: React.FC<SeoMetaProps> = ({
  title,
  description,
  canonicalPath = '',
  type = 'website',
}) => {
  const siteUrl = import.meta.env.VITE_SITE_URL || 'https://hr.codexpetra.com';
  const fullTitle = `${title} | CodexPetra HR Portal`;
  const canonicalUrl = `${siteUrl.replace(/\/$/, '')}/${canonicalPath.replace(/^\//, '')}`;

  useEffect(() => {
    // Document title
    document.title = fullTitle;

    // Helper to set or create meta
    const setMeta = (name: string, content: string, isProperty = false) => {
      const attr = isProperty ? 'property' : 'name';
      let element = document.querySelector(`meta[${attr}="${name}"]`);
      if (!element) {
        element = document.createElement('meta');
        element.setAttribute(attr, name);
        document.head.appendChild(element);
      }
      element.setAttribute('content', content);
    };

    setMeta('description', description);
    setMeta('og:title', fullTitle, true);
    setMeta('og:description', description, true);
    setMeta('og:url', canonicalUrl, true);
    setMeta('og:type', type, true);
    setMeta('twitter:card', 'summary_large_image');
    setMeta('twitter:title', fullTitle);
    setMeta('twitter:description', description);

    // Canonical link
    let canonical = document.querySelector('link[rel="canonical"]');
    if (!canonical) {
      canonical = document.createElement('link');
      canonical.setAttribute('rel', 'canonical');
      document.head.appendChild(canonical);
    }
    canonical.setAttribute('href', canonicalUrl);
  }, [fullTitle, description, canonicalUrl, type]);

  return null;
};
