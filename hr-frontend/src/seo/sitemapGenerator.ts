import { SitemapData } from '../api/types';

export function generateSitemapXml(
  data: SitemapData,
  siteUrl: string = 'https://hr.codexpetra.com'
): string {
  const base = siteUrl.replace(/\/$/, '');
  const now = new Date().toISOString().split('T')[0];

  const staticUrls = [
    { loc: `${base}/`, priority: '1.0', changefreq: 'daily', lastmod: now },
    { loc: `${base}/companies`, priority: '0.95', changefreq: 'weekly', lastmod: now },
    { loc: `${base}/academy`, priority: '0.95', changefreq: 'weekly', lastmod: now },
    { loc: `${base}/mock-interview`, priority: '0.95', changefreq: 'weekly', lastmod: now },
    { loc: `${base}/dashboard`, priority: '0.85', changefreq: 'weekly', lastmod: now },
    { loc: `${base}/search`, priority: '0.8', changefreq: 'weekly', lastmod: now },
    { loc: `${base}/privacy`, priority: '0.5', changefreq: 'monthly', lastmod: now },
  ];

  const roleUrls = data.roles.map((slug) => ({
    loc: `${base}/roles/${slug}`,
    priority: '0.9',
    changefreq: 'weekly',
  }));

  const companyUrls = data.companies.map((slug) => ({
    loc: `${base}/companies/${slug}`,
    priority: '0.85',
    changefreq: 'weekly',
  }));

  const questionUrls = data.questions.map((q) => ({
    loc: `${base}/questions/${q.slug}`,
    priority: '0.95',
    changefreq: 'monthly',
    lastmod: q.updated_at ? q.updated_at.split('T')[0] : now,
  }));

  const allUrls = [...staticUrls, ...roleUrls, ...companyUrls, ...questionUrls];

  const xmlUrls = allUrls
    .map(
      (u) => `  <url>
    <loc>${u.loc}</loc>
    <priority>${u.priority}</priority>
    <changefreq>${u.changefreq}</changefreq>${
      (u as any).lastmod ? `\n    <lastmod>${(u as any).lastmod}</lastmod>` : ''
    }
  </url>`
    )
    .join('\n');

  return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${xmlUrls}
</urlset>`;
}
