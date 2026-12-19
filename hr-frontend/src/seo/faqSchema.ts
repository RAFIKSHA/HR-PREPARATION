import { QuestionDetail } from '../api/types';

export function generateFaqSchema(question: QuestionDetail) {
  const answersList = question.answer_versions.map((ver) => ({
    '@type': 'Answer',
    text: `[${ver.profile_label} Profile]: ${ver.sample_response}`,
  }));

  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: [
      {
        '@type': 'Question',
        name: question.text,
        acceptedAnswer: answersList[0] || undefined,
        suggestedAnswer: answersList.slice(1),
      },
    ],
  };
}
