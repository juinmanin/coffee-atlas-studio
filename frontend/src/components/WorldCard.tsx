import { World } from '@/lib/types';

interface Props {
  world: World;
  onSelect?: (id: string) => void;
  onDelete?: (id: string) => void;
}

export default function WorldCard({ world, onSelect, onDelete }: Props) {
  return (
    <div className="border rounded-lg p-4 bg-white shadow-sm">
      <h3 className="text-lg font-semibold">{world.title}</h3>
      <p className="text-sm text-zinc-600 mt-1">{world.premise}</p>
      <p className="text-xs text-zinc-500 mt-2">Canon: {world.canon_version}</p>
      <p className="text-xs mt-2">금지 모티프: {(world.prohibited_motifs || []).join(', ') || '없음'}</p>
      <div className="mt-3 flex gap-2">
        {onSelect && <button className="px-3 py-1 text-sm bg-zinc-800 text-white rounded" onClick={() => onSelect(world.world_id)}>선택</button>}
        {onDelete && <button className="px-3 py-1 text-sm bg-red-600 text-white rounded" onClick={() => onDelete(world.world_id)}>삭제</button>}
      </div>
    </div>
  );
}
