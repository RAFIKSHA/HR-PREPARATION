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

  // 2. Generate sitemap.xml
  const sitemapXml = generateSitemapXml(sitemapData, siteUrl);
  fs.writeFileSync(path.join(distDir, 'sitemap.xml'), sitemapXml, 'utf-8');
  console.log(`📄 Generated dist/sitemap.xml with ${sitemapData.questions.length} questions.`);

  // 3. Pre-render Question Pages
  let count = 0;
  for (const qItem of sitemapData.questions) {
    const questionObj = MOCK_QUESTIONS.find(mq => mq.slug === qItem.slug);
    const title = questionObj ? `${questionObj.text} | CodexPetra HR Portal` : `HR Interview Question | CodexPetra`;
    const desc = questionObj
      ? `Master the HR interview question: "${questionObj.text}". Includes 6 tailored answers for Fresher, Experienced, Technical, Simple English, Professional, and Internship.`
      : `CodexPetra HR Interview Preparation Portal.`;
    const canonical = `${siteUrl}/questions/${qItem.slug}`;

    let pageHtml = indexHtml
      .replace(/<title>.*?<\/title>/, `<title>${title}</title>`)
      .replace(/<meta name="description" content=".*?" \/>/, `<meta name="description" content="${desc}" />`);

    // Inject canonical link and OpenGraph tags
    const extraTags = `
    <link rel="canonical" href="${canonical}" />
    <meta property="og:title" content="${title}" />
    <meta property="og:description" content="${desc}" />
    <meta property="og:url" content="${canonical}" />
    `;
    pageHtml = pageHtml.replace('</head>', `${extraTags}\n</head>`);

    // Inject FAQPage Schema if question detail available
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

  // 4. Pre-render Role Pages
  for (const roleSlug of sitemapData.roles) {
    const roleObj = MOCK_ROLES.find(r => r.slug === roleSlug);
    const title = roleObj ? `${roleObj.name} HR Interview Questions | CodexPetra` : `Role Interview Questions`;
    const desc = `Prepare for ${roleObj?.name || 'tech'} HR interview rounds with sample answers and behavioral guidance.`;
    const canonical = `${siteUrl}/roles/${roleSlug}`;

    let pageHtml = indexHtml
      .replace(/<title>.*?<\/title>/, `<title>${title}</title>`)
      .replace(/<meta name="description" content=".*?" \/>/, `<meta name="description" content="${desc}" />`);

    const extraTags = `
    <link rel="canonical" href="${canonical}" />
    <meta property="og:title" content="${title}" />
    <meta property="og:description" content="${desc}" />
    <meta property="og:url" content="${canonical}" />
    `;
    pageHtml = pageHtml.replace('</head>', `${extraTags}\n</head>`);

    const outDir = path.join(distDir, 'roles', roleSlug);
    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(path.join(outDir, 'index.html'), pageHtml, 'utf-8');
  }
  console.log(`✨ Pre-rendered ${sitemapData.roles.length} role pages to dist/roles/`);

  // 5. Pre-render Company Pages
  for (const compSlug of sitemapData.companies) {
    const compObj = MOCK_COMPANIES.find(c => c.slug === compSlug);
    const title = compObj ? `${compObj.name} HR Interview Questions | CodexPetra` : `Company Interview Questions`;
    const desc = `Interview questions reported by candidates for ${compObj?.name || 'hiring company'}. Includes 6 answer profiles.`;
    const canonical = `${siteUrl}/companies/${compSlug}`;

    let pageHtml = indexHtml
      .replace(/<title>.*?<\/title>/, `<title>${title}</title>`)
      .replace(/<meta name="description" content=".*?" \/>/, `<meta name="description" content="${desc}" />`);

    const extraTags = `
    <link rel="canonical" href="${canonical}" />
    <meta property="og:title" content="${title}" />
    <meta property="og:description" content="${desc}" />
    <meta property="og:url" content="${canonical}" />
    `;
    pageHtml = pageHtml.replace('</head>', `${extraTags}\n</head>`);

    const outDir = path.join(distDir, 'companies', compSlug);
    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(path.join(outDir, 'index.html'), pageHtml, 'utf-8');
  }
  console.log(`✨ Pre-rendered ${sitemapData.companies.length} company pages to dist/companies/`);

  console.log('🎉 Pre-rendering pipeline successfully completed!');
}

prerender();
