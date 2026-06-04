import { QAResult } from '@/lib/types';

const COLOR_MAP: Record<string, string> = {
  GREEN: 'bg-green-500',
  YELLOW: 'bg-yellow-400',
  RED: 'bg-red-500',
};

export default function QATrafficLight({ result }: { result: QAResult | null }) {
  if (!result) return <div className="text-sm text-zinc-500">QA 결과가 없습니다.</div>;

  return (
    <div className="space-y-3">
      <div className="flex items-center gap-2 font-semibold">
        <span className={`w-3 h-3 rounded-full ${COLOR_MAP[result.overall] || 'bg-zinc-400'}`} />
        Overall: {result.overall}
      </div>
      {Object.entries(result.checks).map(([key, value]) => (
        <div key={key} className="border rounded p-2">
          <div className="flex items-center gap-2 text-sm font-medium">
            <span className={`w-2.5 h-2.5 rounded-full ${COLOR_MAP[value.status] || 'bg-zinc-400'}`} />
            {key} ({value.status})
          </div>
          <p className="text-xs text-zinc-600 mt-1">{value.message}</p>
        </div>
      ))}
    </div>
  );
}
