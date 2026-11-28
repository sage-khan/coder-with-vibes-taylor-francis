/**
 * One row in the client table. Expands the chapter's own minimal snippet
 * with the accessibility requirements it names explicitly:
 *
 *   - overdue status pairs color with a text label and an icon, never
 *     color alone (red-text-only fails colorblind users)
 *   - the action button has a screen-reader-announceable label naming the
 *     specific client, not just "Log Contact" repeated identically on
 *     every row
 *   - focus states are visible (see App.css's :focus-visible rules); this
 *     component just has to make sure every interactive element is a real
 *     <button>, not a div with an onClick, so the browser's own focus and
 *     keyboard handling apply for free
 */
function ClientRow({ client, onLogContact }) {
  return (
    <tr className={client.overdue ? "row-overdue" : ""}>
      <td data-label="Name">{client.name}</td>
      <td data-label="Last Contacted">{client.last_contacted_at ?? "Never"}</td>
      <td data-label="Status">
        {client.overdue ? (
          <span className="status-badge status-overdue">
            <span aria-hidden="true">&#9888;</span> Overdue
          </span>
        ) : (
          <span className="status-badge status-ok">
            <span aria-hidden="true">&#10003;</span> On track
          </span>
        )}
      </td>
      <td data-label="Action">
        <button
          type="button"
          onClick={() => onLogContact(client.id)}
          aria-label={`Log a new contact with ${client.name}`}
        >
          Log Contact
        </button>
      </td>
    </tr>
  );
}

export default ClientRow;
