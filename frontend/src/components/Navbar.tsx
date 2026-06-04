import Link from 'next/link';

export default function Navbar() {
  return (
    <nav className="bg-zinc-900 text-white px-6 py-4 flex gap-4">
      <Link href="/" className="font-semibold">Coffee Atlas Studio</Link>
      <Link href="/worlds">세계관 관리</Link>
      <Link href="/episodes">에피소드 생성</Link>
      <Link href="/assets">자산 관리</Link>
    </nav>
  );
}
