// Monaco editor (the editor MURAYON Studio is built on), bundled locally with only
// the basic syntax languages the courses use. Loaded on demand by Editor.tsx.
import * as monaco from 'monaco-editor/esm/vs/editor/editor.api';
import EditorWorker from 'monaco-editor/esm/vs/editor/editor.worker?worker';
import 'monaco-editor/esm/vs/basic-languages/python/python.contribution';
import 'monaco-editor/esm/vs/basic-languages/javascript/javascript.contribution';
import 'monaco-editor/esm/vs/basic-languages/typescript/typescript.contribution';
import 'monaco-editor/esm/vs/basic-languages/cpp/cpp.contribution';
import 'monaco-editor/esm/vs/basic-languages/java/java.contribution';
import 'monaco-editor/esm/vs/basic-languages/rust/rust.contribution';
import 'monaco-editor/esm/vs/basic-languages/swift/swift.contribution';
import 'monaco-editor/esm/vs/basic-languages/lua/lua.contribution';
import 'monaco-editor/esm/vs/basic-languages/shell/shell.contribution';
import 'monaco-editor/esm/vs/basic-languages/sql/sql.contribution';
import 'monaco-editor/esm/vs/basic-languages/html/html.contribution';
import 'monaco-editor/esm/vs/basic-languages/css/css.contribution';

(self as unknown as { MonacoEnvironment: unknown }).MonacoEnvironment = { getWorker: () => new EditorWorker() };

monaco.editor.defineTheme('murayon-dark', {
    base: 'vs-dark', inherit: true,
    rules: [
        { token: 'comment', foreground: '7d828c', fontStyle: 'italic' },
        { token: 'string', foreground: 'c9d9a5' },
        { token: 'number', foreground: 'e0b98a' },
        { token: 'keyword', foreground: '9ec3d8' }
    ],
    colors: {
        'editor.background': '#0f1012', 'editor.foreground': '#e6e3dc', 'editorLineNumber.foreground': '#4b4f57',
        'editorLineNumber.activeForeground': '#a9adb5', 'editor.lineHighlightBackground': '#17191c', 'editorCursor.foreground': '#9ec3d8',
        'editor.selectionBackground': '#2b3a45'
    }
});
monaco.editor.defineTheme('murayon-light', {
    base: 'vs', inherit: true,
    rules: [{ token: 'keyword', foreground: '35647f' }, { token: 'string', foreground: '5a7a2a' }],
    colors: { 'editor.background': '#fbfaf7', 'editor.lineHighlightBackground': '#f1eee8', 'editorCursor.foreground': '#35647f' }
});

export { monaco };
