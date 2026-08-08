import { useEffect, useState } from "react";

import api from "./services/api";

import Header from "./components/Header";
import Sidebar from "./components/Sidebar";
import WelcomeCard from "./components/WelcomeCard";
import ChatWindow from "./components/ChatWindow";
import ChatInput from "./components/ChatInput";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);
  const [documents, setDocuments] = useState([]);

  useEffect(() => {
    const loadDocuments = async () => {
      try {
        const response = await api.get("/documents/");
        setDocuments(response.data);
      } catch (error) {
        console.error("Failed to load documents:", error);
      }
    };

    loadDocuments();
  }, []);

  const askQuestion = async () => {
    if (!question.trim() || loading) return;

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
    } finally {
      setLoading(false);
    }
  };

  const handlePrompt = (prompt) => {
    setQuestion(prompt);
  };

  return (
    <div className="h-screen bg-[#0B1220] text-white flex flex-col">

      <Header />

      <div className="flex flex-1 min-h-0">

        <Sidebar documents={documents} />

        <main className="flex-1 flex flex-col min-w-0">

          <div className="flex-1 overflow-y-auto p-6 sm:p-10">

            {!answer && !loading ? (
              <WelcomeCard onPrompt={handlePrompt} />
            ) : (
              <ChatWindow
                answer={answer}
                loading={loading}
              />
            )}

          </div>

          <ChatInput
            question={question}
            setQuestion={setQuestion}
            askQuestion={askQuestion}
            loading={loading}
          />

        </main>

      </div>

    </div>
  );
}

export default App;