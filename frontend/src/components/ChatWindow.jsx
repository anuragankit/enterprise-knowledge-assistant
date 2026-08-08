import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

function ChatWindow({ answer, loading }) {
  if (loading) {
    return (
      <div className="flex items-center gap-3 text-blue-400 p-8">
        <div className="animate-pulse">🤖</div>
        <span>Nova AI is thinking...</span>
      </div>
    );
  }

  if (!answer) return null;

  return (
    <div className="max-w-5xl mx-auto bg-slate-800/80 border border-slate-700 rounded-2xl p-7 shadow-xl">

      <div className="flex items-center gap-2 mb-6 text-blue-400 font-semibold">
        🧠 Nova AI
      </div>

      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          h1: ({ children }) => (
            <h1 className="text-3xl font-bold mb-5 text-blue-400">
              {children}
            </h1>
          ),

          h2: ({ children }) => (
            <h2 className="text-2xl font-semibold mt-7 mb-3 text-cyan-300">
              {children}
            </h2>
          ),

          h3: ({ children }) => (
            <h3 className="text-xl font-semibold mt-5 mb-2">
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

          td: ({ children }) => (
            <td className="border border-slate-600 px-4 py-3 align-top">
              {children}
            </td>
          ),

          th: ({ children }) => (
            <th className="border border-slate-600 px-4 py-3 text-left">
              {children}
            </th>
          ),
        }}
      >
        {answer}
      </ReactMarkdown>

    </div>
  );
}

export default ChatWindow;