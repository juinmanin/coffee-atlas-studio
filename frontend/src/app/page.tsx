import Link from 'next/link';

const cards = [
  { href: '/worlds', title: '세계관 관리', description: '세계관/캐릭터를 등록하고 관리합니다.' },
  { href: '/episodes', title: '에피소드 생성', description: 'AI 에피소드 생성 및 QA를 실행합니다.' },
  { href: '/assets', title: '자산 관리', description: '생성 자산을 확인하고 업로드 상태를 추적합니다.' },
];

export default function HomePage() {
  return (
    <div className="grid md:grid-cols-3 gap-4">
      {cards.map((card) => (
        <Link key={card.href} href={card.href} className="bg-white rounded-lg border p-5 hover:shadow-sm">
          <h2 className="text-lg font-semibold">{card.title}</h2>
          <p className="text-sm text-zinc-600 mt-2">{card.description}</p>
        </Link>
      ))}
    </div>
  );
}
