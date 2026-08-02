import { useState } from "react";
import api from "./services/api";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const askQuestion = async () => {
    if (!question.trim()) return;

    setLoading(true);
    setAnswer("");

    try {
      const response = await api.post("/chat/", {
        message: question,
      });

      setAnswer(response.data.answer);
    } catch (error) {
      console.error(error);
      setAnswer("❌ Failed to connect to backend.");
    }

    setLoading(false);
  };

  return (
    <div className="h-screen bg-[#0B1220] text-white flex flex-col">

      {/* Header */}
      <header className="h-20 border-b border-slate-700 flex items-center justify-between px-8">

        <div>
          <h1 className="text-3xl font-bold">🧠 Nova AI</h1>
          <p className="text-slate-400">
            Your Enterprise Knowledge Assistant
          </p>
        </div>

        <div className="flex items-center gap-2 text-green-400 font-medium">
          <div className="w-3 h-3 rounded-full bg-green-500"></div>
          Connected
        </div>

      </header>

      <div className="flex flex-1">

        {/* Sidebar */}

        <aside className="w-72 border-r border-slate-700 p-6">

          <h2 className="text-xl font-semibold mb-6">
            📂 Documents
          </h2>

          <p className="text-slate-500">
            No documents uploaded.
          </p>

        </aside>

        {/* Main */}

        <main className="flex-1 flex flex-col">

          {/* Response */}

          <div className="flex-1 overflow-y-auto p-10">

            {!answer && !loading && (

              <div className="text-center mt-40">

                <h2 className="text-5xl font-bold mb-6">
                      🧠 Welcome to Nova AI
                    </h2>

                    <p className="text-slate-300 text-xl mb-10">
                      Transform Documents into Intelligent Conversations
                    </p>

                    <div className="flex justify-center gap-4 flex-wrap">

                      <div className="bg-slate-800 rounded-full px-5 py-2">
                        ⚡ FastAPI
                      </div>

                      <div className="bg-slate-800 rounded-full px-5 py-2">
                        🧩 MCP
                      </div>

                      <div className="bg-slate-800 rounded-full px-5 py-2">
                        📚 FAISS
                      </div>

                      <div className="bg-slate-800 rounded-full px-5 py-2">
                        🤖 Gemini 2.5 Flash
                      </div>

                    </div>

              </div>

            )}

            {loading && (

              <div className="text-xl text-blue-400">

                🤖 Nova AI is thinking...

              </div>

            )}

            {answer && (
  <div className="bg-slate-800 rounded-2xl p-8 overflow-auto">
    <ReactMarkdown
  remarkPlugins={[remarkGfm]}
  components={{
    h1: ({ children }) => (
      <h1 className="text-3xl font-bold mb-6 text-blue-400">
        {children}
      </h1>
    ),

    h2: ({ children }) => (
      <h2 className="text-2xl font-semibold mt-8 mb-4 text-cyan-300">
        {children}
      </h2>
    ),

    h3: ({ children }) => (
      <h3 className="text-xl font-semibold mt-6 mb-3 text-white">
        {children}
      </h3>
    ),

    p: ({ children }) => (
      <p className="mb-4 leading-8 text-slate-200">
        {children}
      </p>
    ),

    ul: ({ children }) => (
      <ul className="list-disc ml-6 mb-4 space-y-2">
        {children}
      </ul>
    ),

    ol: ({ children }) => (
      <ol className="list-decimal ml-6 mb-4 space-y-2">
        {children}
      </ol>
    ),

    li: ({ children }) => (
      <li className="text-slate-200">
        {children}
      </li>
    ),

    strong: ({ children }) => (
      <strong className="font-bold text-white">
        {children}
      </strong>
    ),

    table: ({ children }) => (
      <div className="overflow-x-auto my-6 rounded-xl border border-slate-700">
        <table className="min-w-full border-collapse text-sm">
          {children}
        </table>
      </div>
    ),

    thead: ({ children }) => (
      <thead className="bg-slate-700">
        {children}
      </thead>
    ),

    tbody: ({ children }) => (
      <tbody className="bg-slate-800">
        {children}
      </tbody>
    ),

    tr: ({ children }) => (
      <tr className="border-b border-slate-700">
        {children}
      </tr>
    ),

    th: ({ children }) => (
      <th className="border border-slate-600 px-4 py-3 text-left font-semibold whitespace-nowrap">
        {children}
      </th>
    ),

    td: ({ children }) => (
      <td className="border border-slate-600 px-4 py-3 align-top">
        {children}
      </td>
    ),
  }}
>
  {answer}
</ReactMarkdown>
  </div>
)}

          </div>

          {/* Input */}

          <div className="border-t border-slate-700 p-6">

            <div className="flex gap-4">

              <input
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === "Enter") {
                    askQuestion();
                  }
                }}
                className="flex-1 bg-slate-800 rounded-xl px-6 py-4 outline-none text-lg"
                placeholder="Ask a question..."
              />

              <button
                onClick={askQuestion}
                className="bg-blue-600 hover:bg-blue-700 px-8 rounded-xl font-semibold"
              >
                🚀 Ask
              </button>

            </div>

          </div>

        </main>

      </div>

    </div>
  );
}

export default App;