import { useCallback, useEffect, useState } from "react";
import ClientRow from "./components/ClientRow.jsx";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:5000";

function App() {
  // The list of clients, fetched once from GET /clients, lives in exactly
  // one place. The overdue flag is never recalculated here; it comes
  // straight from the server on every fetch, per Chapter 21's "no
  // duplicated source of truth" instinct.
  const [clients, setClients] = useState([]);
  const [status, setStatus] = useState("loading"); // "loading" | "ready" | "error"
  const [errorMessage, setErrorMessage] = useState("");
  const [announcement, setAnnouncement] = useState("");

  const fetchClients = useCallback(async () => {
    setStatus("loading");
    try {
      const response = await fetch(`${API_BASE_URL}/clients`);
      if (!response.ok) {
        throw new Error(`GET /clients failed with status ${response.status}`);
      }
      const data = await response.json();
      setClients(data);
      setStatus("ready");
    } catch (error) {
      setErrorMessage(error.message);
      setStatus("error");
    }
  }, []);

  useEffect(() => {
    fetchClients();
  }, [fetchClients]);

  const handleLogContact = useCallback(
    async (clientId) => {
      const client = clients.find((c) => c.id === clientId);
      try {
        const response = await fetch(
          `${API_BASE_URL}/clients/${clientId}/contact`,
          { method: "POST" }
        );
        if (!response.ok) {
          throw new Error(`POST /clients/${clientId}/contact failed with status ${response.status}`);
        }
        // Re-fetch rather than patch local state by hand: the server is
        // the single source of truth for `overdue`, so re-asking it is
        // simpler and safer than recomputing that flag in the browser.
        await fetchClients();
        setAnnouncement(`Contact logged for ${client?.name ?? "client"}.`);
      } catch (error) {
        setAnnouncement(`Could not log contact: ${error.message}`);
      }
    },
    [clients, fetchClients]
  );

  return (
    <main>
      <h1>Client Check-In Tracker</h1>
      <p className="subtitle">
        Every client, when they were last contacted, and a clear flag on anything overdue.
      </p>

      {/* A visually hidden live region so screen reader users hear the
          result of clicking "Log Contact" without needing to re-read the
          whole table. */}
      <div role="status" aria-live="polite" className="visually-hidden">
        {announcement}
      </div>

      {status === "loading" && <p>Loading clients...</p>}

      {status === "error" && (
        <p role="alert" className="error-message">
          Could not load clients: {errorMessage}
        </p>
      )}

      {status === "ready" && (
        <div className="table-wrapper">
          <table>
            <caption className="visually-hidden">List of clients and their check-in status</caption>
            <thead>
              <tr>
                <th scope="col">Name</th>
                <th scope="col">Last Contacted</th>
                <th scope="col">Status</th>
                <th scope="col">Action</th>
              </tr>
            </thead>
            <tbody>
              {clients.map((client) => (
                <ClientRow
                  key={client.id}
                  client={client}
                  onLogContact={handleLogContact}
                />
              ))}
            </tbody>
          </table>
          {clients.length === 0 && (
            <p>No clients yet. Seed the database (see the README) to get started.</p>
          )}
        </div>
      )}
    </main>
  );
}

export default App;
