import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { generateSitemapXml } from '../src/seo/sitemapGenerator';
import { MOCK_QUESTIONS, MOCK_ROLES, MOCK_COMPANIES, MOCK_CATEGORIES } from '../src/api/mockData';
import { generateFaqSchema } from '../src/seo/faqSchema';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const distDir = path.resolve(__dirname, '../dist');
const siteUrl = process.env.VITE_SITE_URL || 'https://hr.codexpetra.com';

const HUB_PAGES = [
  {
    route: 'companies',
    title: 'Explore 59 Companies | CodexPetra HR',
    desc: 'Browse 59 companies across 8 industries with hiring stages, values, tech stack, and mapped interview questions.',
  },
  {
    route: 'academy',
    title: 'Communication Academy | CodexPetra HR',
    desc: 'Learn STAR, PREP, PPF, and Think-Aloud speaking frameworks with clear weak vs. improved interview answer comparisons.',
  },
  {
    route: 'mock-interview',
    title: 'Timed Mock Interviews | CodexPetra HR',
    desc: 'Practice randomized HR, behavioral, aptitude, puzzle, and technical questions under a live timer with performance feedback.',
  },
  {
    route: 'dashboard',
    title: 'My Preparation Dashboard | CodexPetra HR',
    desc: 'Track mastered questions, saved bookmarks, mock interview attempts, and weak topics in your CodexPetra HR dashboard.',
  },
  {
    route: 'search',
    title: 'Search Interview Questions | CodexPetra HR',
    desc: 'Search 440+ interview questions by topic, company, role, or keyword with 6 tailored answer profiles.',
  },
  {
    route: 'privacy',
    title: 'Privacy & DPDP Compliance | CodexPetra HR',
    desc: 'Read how CodexPetra HR follows India DPDP Act 2023 rules with explicit consent, zero required PII, export, and one-click erasure.',
  },
];

function applyPageMeta(template: string, title: string, desc: string, canonical: string): string {
  return template
    .replace(/<title>.*?<\/title>/, `<title>${title}</title>`)
    .replace(/<meta name="description" content=".*?" \/>/, `<meta name="description" content="${desc}" />`)
    .replace(/<link rel="canonical" href=".*?" \/>/, `<link rel="canonical" href="${canonical}" />`)
    .replace(/<meta property="og:title" content=".*?" \/>/, `<meta property="og:title" content="${title}" />`)
    .replace(/<meta property="og:description" content=".*?" \/>/, `<meta property="og:description" content="${desc}" />`)
    .replace(/<meta property="og:url" content=".*?" \/>/, `<meta property="og:url" content="${canonical}" />`)
    .replace(/<meta name="twitter:title" content=".*?" \/>/, `<meta name="twitter:title" content="${title}" />`)
    .replace(/<meta name="twitter:description" content=".*?" \/>/, `<meta name="twitter:description" content="${desc}" />`);
}

async function prerender() {
  console.log('🚀 Starting SEO Pre-rendering pipeline for CodexPetra HR Portal...');

  if (!fs.existsSync(distDir)) {
    console.error('❌ dist/ directory not found. Run "npm run build" first.');
    process.exit(1);
  }

  const templatePath = path.join(distDir, 'index.html');
  const indexHtml = fs.readFileSync(templatePath, 'utf-8');

  // 1. Fetch published slugs from local API or fallback to mock data
  let sitemapData = {
    questions: MOCK_QUESTIONS.map(q => ({ slug: q.slug, updated_at: q.updated_at })),
    categories: MOCK_CATEGORIES.map(c => c.slug),
    roles: MOCK_ROLES.map(r => r.slug),
    companies: MOCK_COMPANIES.map(c => c.slug),
  };

  try {
    const apiUrl = process.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api';
    const res = await fetch(`${apiUrl}/sitemap/`);
    if (res.ok) {
      sitemapData = await res.json();
      console.log(`✅ Loaded live sitemap data from ${apiUrl}`);
    }
  } catch (e) {
    console.log('ℹ️ Local API offline. Using fallback mock content for pre-rendering.');
  }

  // 2. Generate sitemap.xml (also copy to public/ if needed, written to dist/sitemap.xml)
  const sitemapXml = generateSitemapXml(sitemapData, siteUrl);
  fs.writeFileSync(path.join(distDir, 'sitemap.xml'), sitemapXml, 'utf-8');
  console.log(`📄 Generated dist/sitemap.xml with ${HUB_PAGES.length + 1} hub pages, ${sitemapData.roles.length} roles, ${sitemapData.companies.length} companies, and ${sitemapData.questions.length} questions.`);

  // 3. Pre-render Main Hub Pages (for Google Sitelinks)
  for (const hub of HUB_PAGES) {
    const canonical = `${siteUrl}/${hub.route}`;
    const pageHtml = applyPageMeta(indexHtml, hub.title, hub.desc, canonical);
    const outDir = path.join(distDir, hub.route);
    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(path.join(outDir, 'index.html'), pageHtml, 'utf-8');
  }
  console.log(`✨ Pre-rendered ${HUB_PAGES.length} main hub pages for Google Sitelinks.`);

  // 4. Pre-render Question Pages
  let count = 0;
  for (const qItem of sitemapData.questions) {
    const questionObj = MOCK_QUESTIONS.find(mq => mq.slug === qItem.slug);
    const title = questionObj ? `${questionObj.text} | CodexPetra HR` : `HR Interview Question | CodexPetra HR`;
    const desc = questionObj
      ? `Master the interview question: "${questionObj.text}". Includes 6 tailored answers for Fresher, Experienced, Technical, Simple English, Professional, and Internship.`
      : `CodexPetra HR Interview Preparation Portal.`;
    const canonical = `${siteUrl}/questions/${qItem.slug}`;

    let pageHtml = applyPageMeta(indexHtml, title, desc, canonical);

    if (questionObj) {
      const faqJson = JSON.stringify(generateFaqSchema(questionObj)).replace(/</g, '\\u003c');
      const schemaScript = `\n<script type="application/ld+json" id="faq-json-ld">${faqJson}</script>\n`;
      pageHtml = pageHtml.replace('</head>', `${schemaScript}</head>`);
    }

    const outDir = path.join(distDir, 'questions', qItem.slug);
    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(path.join(outDir, 'index.html'), pageHtml, 'utf-8');
    count++;
  }
  console.log(`✨ Pre-rendered ${count} public question pages to dist/questions/`);

  // 5. Pre-render Role Pages
  for (const roleSlug of sitemapData.roles) {
    const roleObj = MOCK_ROLES.find(r => r.slug === roleSlug);
    const title = roleObj ? `${roleObj.name} Interview Questions | CodexPetra HR` : `Role Interview Questions | CodexPetra HR`;
    const desc = `Prepare for ${roleObj?.name || 'tech'} interview rounds with simple spoken answers and behavioral guidance.`;
    const canonical = `${siteUrl}/roles/${roleSlug}`;
    const pageHtml = applyPageMeta(indexHtml, title, desc, canonical);

    const outDir = path.join(distDir, 'roles', roleSlug);
    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(path.join(outDir, 'index.html'), pageHtml, 'utf-8');
  }
  console.log(`✨ Pre-rendered ${sitemapData.roles.length} role pages to dist/roles/`);

  // 6. Pre-render Company Pages
  for (const compSlug of sitemapData.companies) {
    const compObj = MOCK_COMPANIES.find(c => c.slug === compSlug);
    const title = compObj ? `${compObj.name} Interview Questions | CodexPetra HR` : `Company Interview Questions | CodexPetra HR`;
    const desc = `Interview questions reported by candidates for ${compObj?.name || 'hiring company'}. Includes 6 answer profiles.`;
    const canonical = `${siteUrl}/companies/${compSlug}`;
    const pageHtml = applyPageMeta(indexHtml, title, desc, canonical);

    const outDir = path.join(distDir, 'companies', compSlug);
    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(path.join(outDir, 'index.html'), pageHtml, 'utf-8');
  }
  console.log(`✨ Pre-rendered ${sitemapData.companies.length} company pages to dist/companies/`);

  console.log('🎉 Pre-rendering pipeline successfully completed!');
}

prerender();
