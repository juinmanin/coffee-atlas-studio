'use client';

import { useEffect, useMemo, useState } from 'react';
import CharacterCard from '@/components/CharacterCard';
import WorldCard from '@/components/WorldCard';
import { charactersApi, worldsApi } from '@/lib/api';
import { Character, World } from '@/lib/types';

export default function WorldsPage() {
  const [worlds, setWorlds] = useState<World[]>([]);
  const [characters, setCharacters] = useState<Character[]>([]);
  const [selectedWorldId, setSelectedWorldId] = useState<string>('');
  const [showWorldForm, setShowWorldForm] = useState(false);

  const [worldForm, setWorldForm] = useState({ title: '', premise: '', permanent_rules: '', prohibited_motifs: '', canon_version: '1.0.0' });
  const [charForm, setCharForm] = useState({ char_id: '', display_name_ko: '', display_name_en: '', visual_anchors: '', emotional_core: '{}' });

  const loadWorlds = async () => setWorlds(await worldsApi.list());
  const loadCharacters = async (worldId?: string) => setCharacters(await charactersApi.list(worldId));

  useEffect(() => {
    loadWorlds();
  }, []);

  useEffect(() => {
    if (selectedWorldId) loadCharacters(selectedWorldId);
  }, [selectedWorldId]);

  const selectedCharacters = useMemo(() => characters.filter((char) => char.world_id === selectedWorldId), [characters, selectedWorldId]);

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold">세계관 & 캐릭터 관리자</h1>
        <button className="px-4 py-2 bg-zinc-900 text-white rounded" onClick={() => setShowWorldForm((v) => !v)}>새 세계관 추가</button>
      </div>

      {showWorldForm && (
        <div className="grid md:grid-cols-2 gap-2 bg-white border rounded p-4">
          <input className="border rounded p-2" placeholder="title" value={worldForm.title} onChange={(e) => setWorldForm({ ...worldForm, title: e.target.value })} />
          <input className="border rounded p-2" placeholder="canon_version" value={worldForm.canon_version} onChange={(e) => setWorldForm({ ...worldForm, canon_version: e.target.value })} />
          <textarea className="border rounded p-2 md:col-span-2" placeholder="premise" value={worldForm.premise} onChange={(e) => setWorldForm({ ...worldForm, premise: e.target.value })} />
          <input className="border rounded p-2" placeholder="permanent_rules (comma)" value={worldForm.permanent_rules} onChange={(e) => setWorldForm({ ...worldForm, permanent_rules: e.target.value })} />
          <input className="border rounded p-2" placeholder="prohibited_motifs (comma)" value={worldForm.prohibited_motifs} onChange={(e) => setWorldForm({ ...worldForm, prohibited_motifs: e.target.value })} />
          <button
            className="px-4 py-2 bg-blue-700 text-white rounded md:col-span-2"
            onClick={async () => {
              await worldsApi.create({
                title: worldForm.title,
                premise: worldForm.premise,
                canon_version: worldForm.canon_version,
                permanent_rules: worldForm.permanent_rules.split(',').map((v) => v.trim()).filter(Boolean),
                prohibited_motifs: worldForm.prohibited_motifs.split(',').map((v) => v.trim()).filter(Boolean),
              });
              setWorldForm({ title: '', premise: '', permanent_rules: '', prohibited_motifs: '', canon_version: '1.0.0' });
              loadWorlds();
            }}
          >
            저장
          </button>
        </div>
      )}

      <div className="grid md:grid-cols-2 gap-4">
        <div className="space-y-3">
          {worlds.map((world) => (
            <WorldCard
              key={world.world_id}
              world={world}
              onSelect={setSelectedWorldId}
              onDelete={async (id) => {
                await worldsApi.remove(id);
                if (id === selectedWorldId) setSelectedWorldId('');
                loadWorlds();
              }}
            />
          ))}
        </div>

        <div className="space-y-3">
          <div className="bg-white border rounded p-4 space-y-2">
            <h2 className="font-semibold">새 캐릭터 추가</h2>
            <input className="w-full border rounded p-2" placeholder="char_id" value={charForm.char_id} onChange={(e) => setCharForm({ ...charForm, char_id: e.target.value })} />
            <input className="w-full border rounded p-2" placeholder="display_name_ko" value={charForm.display_name_ko} onChange={(e) => setCharForm({ ...charForm, display_name_ko: e.target.value })} />
            <input className="w-full border rounded p-2" placeholder="display_name_en" value={charForm.display_name_en} onChange={(e) => setCharForm({ ...charForm, display_name_en: e.target.value })} />
            <input className="w-full border rounded p-2" placeholder="visual_anchors (comma)" value={charForm.visual_anchors} onChange={(e) => setCharForm({ ...charForm, visual_anchors: e.target.value })} />
            <textarea className="w-full border rounded p-2" placeholder="emotional_core JSON" value={charForm.emotional_core} onChange={(e) => setCharForm({ ...charForm, emotional_core: e.target.value })} />
            <button
              className="w-full px-3 py-2 bg-zinc-900 text-white rounded"
              disabled={!selectedWorldId}
              onClick={async () => {
                await charactersApi.create({
                  char_id: charForm.char_id,
                  world_id: selectedWorldId,
                  display_name_ko: charForm.display_name_ko,
                  display_name_en: charForm.display_name_en,
                  visual_anchors: charForm.visual_anchors.split(',').map((v) => v.trim()).filter(Boolean),
                  emotional_core: JSON.parse(charForm.emotional_core || '{}'),
                });
                setCharForm({ char_id: '', display_name_ko: '', display_name_en: '', visual_anchors: '', emotional_core: '{}' });
                loadCharacters(selectedWorldId);
              }}
            >
              캐릭터 저장
            </button>
          </div>

          <div className="space-y-2">
            {selectedCharacters.map((character) => (
              <CharacterCard
                key={character.char_id}
                character={character}
                onDelete={async (id) => {
                  await charactersApi.remove(id);
                  loadCharacters(selectedWorldId);
                }}
              />
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
