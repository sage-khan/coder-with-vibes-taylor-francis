import { useCallback, useEffect, useState } from "react";
import ClientRow from "./components/ClientRow.jsx";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:5000";

function App() {
  // The list of clients, fetched once from GET /clients, lives in exactly
  // one place. Leave it that way: don't add a second piece of state that
  // recalculates `overdue` in the browser, the server is the single
  // source of truth for that flag (Chapter 21).
  const [clients, setClients] = useState([]);
  const [status, setStatus] = useState("loading"); // "loading" | "ready" | "error"
  const [errorMessage, setErrorMessage] = useState("");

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

  // TODO (DRILL): wire this up for real, once you've implemented
  // POST /clients/<id>/contact in the backend (see backend/app.py's TODO).
  // It should:
  //   1. Call that endpoint for the given clientId.
  //   2. Refresh the client list afterward (call fetchClients() again)
  //      rather than trying to patch this component's local state by
  //      hand, so `overdue` always comes from the server, never a
  //      recalculation in the browser.
  //   3. Handle the failure case too: what should the user see if the
  //      request fails?
  const handleLogContact = useCallback((clientId) => {
    console.warn(
      `TODO: implement handleLogContact. Called for client ${clientId}, but nothing happens yet.`
    );
  }, []);

  return (
    <main>
      <h1>Client Check-In Tracker</h1>
      <p className="subtitle">
        Every client, when they were last contacted, and a clear flag on anything overdue.
      </p>

      {status === "loading" && <p>Loading clients...</p>}

      {status === "error" && <p className="error-message">Could not load clients: {errorMessage}</p>}

      {status === "ready" && (
        <div className="table-wrapper">
          <table>
            <thead>
              <tr>
                <th>Name</th>
                <th>Last Contacted</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {clients.map((client) => (
                <ClientRow key={client.id} client={client} onLogContact={handleLogContact} />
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
