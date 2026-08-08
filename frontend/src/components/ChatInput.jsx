function ChatInput({
  question,
  setQuestion,
  askQuestion,
  loading,
}) {
  return (
    <div className="border-t border-slate-700/60 p-5 bg-[#0B1220]/95">

      <div className="flex gap-3 max-w-5xl mx-auto">

        <input
          value={question}
          disabled={loading}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              askQuestion();
            }
          }}
          className="flex-1 bg-slate-800/90 border border-slate-700 focus:border-blue-500 rounded-2xl px-5 py-4 outline-none text-base transition disabled:opacity-50"
          placeholder="Ask anything about your documents..."
        />

        <button
          onClick={askQuestion}
          disabled={loading || !question.trim()}
          className="px-7 rounded-2xl bg-blue-600 hover:bg-blue-500 disabled:bg-slate-700 disabled:text-slate-500 font-semibold transition"
        >
          {loading ? "⏳" : "🚀 Ask"}
        </button>

      </div>

      <p className="text-center text-xs text-slate-600 mt-2">
        Press Enter to send
      </p>

    </div>
  );
}

export default ChatInput;