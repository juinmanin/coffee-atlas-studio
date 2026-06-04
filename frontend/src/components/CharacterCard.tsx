import { Character } from '@/lib/types';

interface Props {
  character: Character;
  onDelete?: (id: string) => void;
}

export default function CharacterCard({ character, onDelete }: Props) {
  return (
    <div className="border rounded-lg p-4 bg-white shadow-sm">
      <h4 className="font-semibold">{character.display_name_ko || character.char_id}</h4>
      <p className="text-sm text-zinc-600">{character.display_name_en}</p>
      <p className="text-xs mt-2">Anchors: {(character.visual_anchors || []).join(', ')}</p>
      {onDelete && <button className="mt-3 px-3 py-1 text-sm bg-red-600 text-white rounded" onClick={() => onDelete(character.char_id)}>삭제</button>}
    </div>
  );
}
