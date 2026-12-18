// CodeMirror 6 editor for Python, themed to match the lesson code blocks.
import { EditorState, Prec } from "@codemirror/state";
import { EditorView, keymap, lineNumbers, highlightActiveLine, highlightActiveLineGutter, drawSelection, highlightSpecialChars } from "@codemirror/view";
import { defaultKeymap, history, historyKeymap, indentWithTab } from "@codemirror/commands";
import { indentOnInput, indentUnit, bracketMatching, syntaxHighlighting, HighlightStyle } from "@codemirror/language";
import { closeBrackets, closeBracketsKeymap } from "@codemirror/autocomplete";
import { python } from "@codemirror/lang-python";
import { tags as t } from "@lezer/highlight";

const colours = HighlightStyle.define([
  { tag: [t.keyword, t.controlKeyword, t.definitionKeyword, t.moduleKeyword, t.operatorKeyword], color: "#c792ff" },
  { tag: [t.bool, t.null, t.self], color: "#ff9cac" },
  { tag: t.function(t.variableName), color: "#82aaff" },
  { tag: t.definition(t.function(t.variableName)), color: "#82aaff", fontWeight: "500" },
  { tag: [t.className, t.definition(t.className)], color: "#ffcb6b" },
  { tag: [t.string, t.special(t.string)], color: "#a5e075" },
  { tag: t.number, color: "#f7a66b" },
  { tag: t.comment, color: "#8b8b8b", fontStyle: "italic" },
  { tag: [t.operator, t.compareOperator, t.arithmeticOperator, t.logicOperator, t.updateOperator], color: "#89ddff" },
  { tag: t.propertyName, color: "#7fdbca" },
  { tag: [t.paren, t.squareBracket, t.brace], color: "#d0d0d0" },
  { tag: t.meta, color: "#ff9cac" },
  { tag: t.variableName, color: "#e8e8e8" }
]);

const theme = EditorView.theme({
  "&": { color: "#e8e8e8", backgroundColor: "transparent", fontSize: ".86rem" },
  ".cm-scroller": { fontFamily: '"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace', lineHeight: "1.6" },
  ".cm-content": { padding: "12px 0", caretColor: "#8ea0ff" },
  ".cm-line": { padding: "0 16px 0 10px" },
  ".cm-gutters": { backgroundColor: "transparent", color: "#5c5c5c", border: "none", paddingLeft: "6px" },
  ".cm-lineNumbers .cm-gutterElement": { minWidth: "2.4ch", padding: "0 6px 0 4px" },
  ".cm-activeLine": { backgroundColor: "rgba(255,255,255,.045)" },
  ".cm-activeLineGutter": { backgroundColor: "transparent", color: "#cfcfcf" },
  ".cm-cursor, .cm-dropCursor": { borderLeft: "2px solid #8ea0ff" },
  "&.cm-focused .cm-selectionBackground, .cm-selectionBackground, ::selection": { backgroundColor: "rgba(142,160,255,.28) !important" },
  ".cm-matchingBracket": { backgroundColor: "rgba(142,160,255,.22)", outline: "1px solid rgba(142,160,255,.5)", color: "inherit !important" },
  ".cm-nonmatchingBracket": { color: "#ff8b8b !important" },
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
