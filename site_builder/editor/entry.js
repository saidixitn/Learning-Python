// CodeMirror 6 editor for Python, themed with the site's CSS variables (light and dark).
import { EditorState, Prec } from "@codemirror/state";
import { EditorView, keymap, lineNumbers, highlightActiveLine, highlightActiveLineGutter, drawSelection, highlightSpecialChars } from "@codemirror/view";
import { defaultKeymap, history, historyKeymap, indentWithTab } from "@codemirror/commands";
import { indentOnInput, indentUnit, bracketMatching, syntaxHighlighting, HighlightStyle } from "@codemirror/language";
import { closeBrackets, closeBracketsKeymap } from "@codemirror/autocomplete";
import { python } from "@codemirror/lang-python";
import { tags as t } from "@lezer/highlight";

// Colours come from CSS variables, so the editor follows the light and dark themes.
const colours = HighlightStyle.define([
  { tag: [t.keyword, t.controlKeyword, t.definitionKeyword, t.moduleKeyword, t.operatorKeyword], color: "var(--sx-kw)" },
  { tag: [t.bool, t.null, t.self], color: "var(--sx-const)" },
  { tag: t.function(t.variableName), color: "var(--sx-fn)" },
  { tag: t.definition(t.function(t.variableName)), color: "var(--sx-fn)", fontWeight: "500" },
  { tag: [t.className, t.definition(t.className)], color: "var(--sx-cls)" },
  { tag: [t.string, t.special(t.string)], color: "var(--sx-str)" },
  { tag: t.number, color: "var(--sx-num)" },
  { tag: t.comment, color: "var(--sx-com)", fontStyle: "italic" },
  { tag: [t.operator, t.compareOperator, t.arithmeticOperator, t.logicOperator, t.updateOperator], color: "var(--sx-op)" },
  { tag: t.propertyName, color: "var(--sx-bi)" },
  { tag: t.meta, color: "var(--sx-dec)" },
  { tag: t.variableName, color: "var(--code-ink)" }
]);

const theme = EditorView.theme({
  "&": { color: "var(--code-ink)", backgroundColor: "transparent", fontSize: ".86rem" },
  ".cm-scroller": { fontFamily: '"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace', lineHeight: "1.65" },
  ".cm-content": { padding: "10px 0 14px", caretColor: "var(--sx-fn)" },
  ".cm-line": { padding: "0 16px 0 10px" },
  ".cm-gutters": { backgroundColor: "transparent", color: "var(--code-faint)", border: "none", paddingLeft: "8px" },
  ".cm-lineNumbers .cm-gutterElement": { minWidth: "2.4ch", padding: "0 6px 0 4px" },
  ".cm-activeLine": { backgroundColor: "var(--code-active)" },
  ".cm-activeLineGutter": { backgroundColor: "transparent", color: "var(--code-ink)" },
  ".cm-cursor, .cm-dropCursor": { borderLeft: "2px solid var(--sx-fn)" },
  "&.cm-focused .cm-selectionBackground, .cm-selectionBackground, ::selection": { backgroundColor: "var(--code-sel) !important" },
  ".cm-matchingBracket": { backgroundColor: "var(--code-sel)", color: "inherit !important" },
  ".cm-nonmatchingBracket": { color: "var(--bad) !important" },
  "&.cm-focused": { outline: "none" }
}, { dark: true });

export function createEditor(parent, doc, { onChange, onRun, minHeight } = {}) {
  const runKeys = Prec.highest(keymap.of([
    { key: "Mod-Enter", run: () => { if (onRun) onRun(); return true; } },
    { key: "Shift-Enter", run: () => { if (onRun) onRun(); return true; } }
  ]));
  const view = new EditorView({
    parent,
    state: EditorState.create({
      doc,
      extensions: [
        runKeys,
        lineNumbers(), highlightActiveLineGutter(), highlightSpecialChars(), history(), drawSelection(),
        indentOnInput(), bracketMatching(), closeBrackets(), highlightActiveLine(),
        indentUnit.of("    "), EditorState.tabSize.of(4),
        python(), syntaxHighlighting(colours), theme,
        keymap.of([...closeBracketsKeymap, ...defaultKeymap, ...historyKeymap, indentWithTab]),
        EditorView.updateListener.of((u) => { if (u.docChanged && onChange) onChange(u.state.doc.toString()); }),
        EditorView.theme({ ".cm-content, .cm-gutter": { minHeight: minHeight || "0" } }),
        EditorView.contentAttributes.of({ "aria-label": "Python code editor" })
      ]
    })
  });
  return {
    view,
    get value() { return view.state.doc.toString(); },
    set value(text) { view.dispatch({ changes: { from: 0, to: view.state.doc.length, insert: text } }); },
    focus() { view.focus(); }
  };
}
