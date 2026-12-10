/**
 * MURAYON Academy emblem: the MURAYON two-peak mountain with the floating summit
 * replaced by an upright, sharpened pencil (graphite point, scalloped wood, faceted
 * barrel). Same 1024 grid as the master emblem. Colours follow the theme (academy.css).
 */
export const AcademyMark = ({ size = 16 }: { size?: number }) => (
    <svg className='mu-mark acad-mark' width={size} height={size} viewBox='212 212 600 600' aria-hidden='true'>
        <path className='mu-mark-body' d='M227 788 L383 430 L503 613 L580 443 L695 443 L797 788 Z' />
        <path className='mu-mark-peak' d='M587 320 L603 327 L620 320 L637 327 L654 320 L671 327 L687 320 L687 408 L587 408 Z' />
        <path className='acad-mark-cut' d='M620 327 L620 408 M654 327 L654 408' />
        <path className='acad-mark-wood' d='M637 222 L587 320 L603 327 L620 320 L637 327 L654 320 L671 327 L687 320 Z' />
        <path className='mu-mark-body' d='M637 222 L617 261 L657 261 Z' />
    </svg>
);
