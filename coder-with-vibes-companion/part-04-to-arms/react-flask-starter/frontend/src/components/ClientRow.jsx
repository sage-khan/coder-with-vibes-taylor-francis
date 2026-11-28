/**
 * One row in the client table. This is close to the chapter's own minimal
 * snippet on purpose, it's your starting point, not the finished version.
 *
 * TODO (DRILL, Stretch): the chapter calls out three accessibility
 * requirements this row doesn't meet yet:
 *
 *   1. The overdue flag below is color only (`row-overdue` just changes
 *      the row's background). Red-on-white fails colorblind users. Add a
 *      text label and an icon alongside the color, not instead of it, so
 *      the status is legible without relying on color at all. See
 *      ../../../react-flask-solution/frontend/src/components/ClientRow.jsx
 *      for one way to do this (a small status-badge span with both an
 *      icon and the word "Overdue" / "On track"), but write your own
 *      version rather than just copying it.
 *   2. The "Log Contact" button below has no accessible name beyond its
 *      own visible text, which is identical on every row. A screen reader
 *      user tabbing through ten rows hears "Log Contact" ten times with
 *      no way to tell them apart. Give the button an aria-label that
 *      includes the client's name.
 *   3. There's no visible focus style yet (see App.css's TODO). Once
 *      that's added, tab through this table with a mouse unplugged and
 *      confirm you can always see which element is focused.
 */
function ClientRow({ client, onLogContact }) {
  return (
    <tr className={client.overdue ? "row-overdue" : ""}>
      <td>{client.name}</td>
      <td>{client.last_contacted_at ?? "Never"}</td>
      <td>
        <button onClick={() => onLogContact(client.id)}>Log Contact</button>
      </td>
    </tr>
  );
}

export default ClientRow;
