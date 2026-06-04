'use client';

interface Props {
  enabled: boolean;
  onChange: (value: boolean) => void;
}

export default function AutoToggle({ enabled, onChange }: Props) {
  return (
    <div className="space-y-2">
      <label className="flex items-center gap-2 text-sm font-medium">
        <input type="checkbox" checked={enabled} onChange={(e) => onChange(e.target.checked)} />
        완전 자동화
      </label>
      {enabled && <p className="text-xs text-red-600">자동화 모드: 검수 단계를 건너뜁니다</p>}
    </div>
  );
}
