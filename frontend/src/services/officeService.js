/**
 * Office.js access helpers.
 *
 * Purpose:
 * - Isolate Word document extraction logic.
 * - Keep Office runtime specifics out of React components.
 */

/**
 * Returns selected text if available, otherwise full document body text.
 *
 * NOTE: This assumes Office.js is available in the add-in runtime.
 * TODO: Add robust error handling for host capability checks.
 */
export async function getDocumentTextOrSelection() {
  return Word.run(async (context) => {
    const selection = context.document.getSelection();
    const body = context.document.body;

    selection.load("text");
    body.load("text");
    await context.sync();

    return selection.text?.trim() ? selection.text : body.text;
  });
}
