'use client';

import React, { useState, useRef, useEffect } from 'react';
import {
  MainContainer,
  ChatContainer,
  MessageList,
  Message,
  MessageInput,
  ConversationHeader,
  TypingIndicator
} from '@chatscope/chat-ui-kit-react';
import '@chatscope/chat-ui-kit-styles/dist/default/styles.min.css';
import { FiMic, FiSend, FiCheck, FiCheckCircle, FiX, FiUser, FiZap, FiLoader, FiTrash2, FiEdit2, FiPlus, FiRefreshCw } from 'react-icons/fi';
import { useTask } from '@/contexts/TaskContext';

const ChatPage: React.FC = () => {
  const [inputValue, setInputValue] = useState<string>('');
  const [messages, setMessages] = useState<Array<{
    id: string;
    text: string;
    sender: 'user' | 'ai';
    timestamp: Date;
    status?: 'sending' | 'delivered' | 'read';
  }>>([
    {
      id: 'welcome-1',
      text: 'Hello! I\'m your AI Todo Assistant. How can I help you manage your tasks today?',
      sender: 'ai' as const,
      timestamp: new Date(Date.now() - 10000),
    },
    {
      id: 'welcome-2',
      text: 'You can ask me to add, update, complete, or delete tasks using natural language.',
      sender: 'ai' as const,
      timestamp: new Date(Date.now() - 5000),
    }
  ]);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [isVoiceActive, setIsVoiceActive] = useState<boolean>(false);
  const [voiceTranscript, setVoiceTranscript] = useState<string>('');
  const [suggestedPrompts, setSuggestedPrompts] = useState<string[]>([
    "Add a task to buy groceries",
    "Show me my pending tasks",
    "Mark the meeting task as completed",
    "Delete the old task"
  ]);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const recognitionRef = useRef<any>(null);
  const { fetchTodos } = useTask();

  // Initialize speech recognition if browser supports it
  useEffect(() => {
    if (typeof window !== 'undefined' && 'webkitSpeechRecognition' in window) {
      const SpeechRecognition = (window as any).webkitSpeechRecognition || (window as any).SpeechRecognition;
      if (SpeechRecognition) {
        const recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = true;
        recognition.lang = 'en-US';

        recognition.onresult = (event: any) => {
          let transcript = '';
          for (let i = event.resultIndex; i < event.results.length; i++) {
            if (event.results[i].isFinal) {
              transcript += event.results[i][0].transcript;
            } else {
              transcript += event.results[i][0].transcript;
            }
          }
          setVoiceTranscript(transcript);
        };

        recognition.onerror = (event: any) => {
          console.error('Speech recognition error', event.error);
          setIsVoiceActive(false);
        };

        recognition.onend = () => {
          if (isVoiceActive) {
            recognition.start();
          }
        };

        recognitionRef.current = recognition;
      }
    }
  }, [isVoiceActive]);

  // Scroll to bottom of messages
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSendMessage = async (text: string = inputValue) => {
    if (!text.trim() || isLoading) return;

    // Add user message
    const userMessage = {
      id: Date.now().toString(),
      text: text,
      sender: 'user' as const,
      timestamp: new Date(),
      status: 'sending' as const
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Call our local API to process the command (which forwards to backend)
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: text }),
      });

      if (!response.ok) {
        throw new Error(`Error: ${response.status} - ${(await response.json()).error}`);
      }

      const data = await response.json();

      // Update user message status to delivered
      setMessages(prev => prev.map(msg =>
        msg.id === userMessage.id ? { ...msg, status: 'delivered' } : msg
      ));

      // Add AI response
      const aiMessage = {
        id: (Date.now() + 1).toString(),
        text: data.message || 'I processed your request.',
        sender: 'ai' as const,
        timestamp: new Date()
      };

      setMessages(prev => [...prev, aiMessage]);

      // Refresh tasks after AI command
      fetchTodos();
    } catch (error: any) {
      console.error('Error processing AI command:', error);

      // Update user message status to show error
      setMessages(prev => prev.map(msg =>
        msg.id === userMessage.id
          ? {
              ...msg,
              status: 'delivered',
              text: `${msg.text} (Failed to process)`
            }
          : msg
      ));

      // Add error message
      const errorMessage = {
        id: (Date.now() + 1).toString(),
        text: error.message || 'Sorry, I encountered an error processing your request. Please try again.',
        sender: 'ai' as const,
        timestamp: new Date()
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleVoiceToggle = () => {
    if (typeof window !== 'undefined' && recognitionRef.current) {
      if (isVoiceActive) {
        recognitionRef.current.stop();
        setIsVoiceActive(false);

        // If we have a transcript, send it as a message
        if (voiceTranscript.trim()) {
          handleSendMessage(voiceTranscript);
          setVoiceTranscript('');
        }
      } else {
        setVoiceTranscript('');
        recognitionRef.current.start();
        setIsVoiceActive(true);
      }
    } else {
      alert('Speech recognition is not supported in your browser.');
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const handleSuggestedPromptClick = (prompt: string) => {
    setInputValue(prompt);
  };

  // Custom message renderer to add status indicators
  const renderCustomMessage = (message: any) => {
    return (
      <Message
        model={message}
        avatarPosition={message.sender === 'user' ? 'right' : 'left'}
      >
        <Message.Footer
          sentTime={message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
          info={
            message.sender === 'user' && message.status && (
              <span className="flex items-center ml-2">
                {message.status === 'sending' && <FiSend className="text-gray-400" />}
                {message.status === 'delivered' && <FiCheck className="text-blue-500" />}
                {message.status === 'read' && <FiCheckCircle className="text-blue-500" />}
              </span>
            )
          }
        />
      </Message>
    );
  };

  return (
    <div className="relative min-h-screen bg-gradient-to-br from-gray-50 via-purple-50 to-pink-50">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex flex-col h-[calc(100vh-200px)]">
          {/* Chat Header */}
          <div className="mb-6">
            <div className="flex items-center justify-between">
              <div>
                <h1 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600">
                  AI Todo Assistant
                </h1>
                <p className="text-gray-600 mt-2">
                  Chat with your AI assistant to manage your tasks naturally
                </p>
              </div>
              <button
                onClick={() => fetchTodos()}
                className="flex items-center bg-white border border-gray-300 rounded-lg px-4 py-2 text-gray-700 hover:bg-gray-50 transition-colors"
              >
                <FiRefreshCw className={`mr-2 ${isLoading ? 'animate-spin' : ''}`} />
                Refresh Tasks
              </button>
            </div>
          </div>

          {/* Chat Container */}
          <MainContainer className="flex-1 border border-gray-200 rounded-xl shadow-lg bg-white overflow-hidden">
            <ChatContainer>
              <ConversationHeader className="bg-gradient-to-r from-purple-600 to-pink-600 text-white">
                <ConversationHeader.LeftContent>
                  <div className="flex items-center">
                    <div className="bg-white/20 p-2 rounded-full mr-3">
                      <FiZap className="text-white" />
                    </div>
                    <div>
                      <ConversationHeader.Title className="text-white">AI Todo Assistant</ConversationHeader.Title>
                      <ConversationHeader.Subtitle className="text-purple-100">Always ready to help</ConversationHeader.Subtitle>
                    </div>
                  </div>
                </ConversationHeader.LeftContent>
                <ConversationHeader.Actions>
                  <button
                    onClick={handleVoiceToggle}
                    className={`p-2 rounded-full ${isVoiceActive ? 'bg-red-500 text-white' : 'bg-white/20 text-white'} hover:bg-opacity-80 transition-colors`}
                    title={isVoiceActive ? "Stop listening" : "Start voice input"}
                  >
                    <FiMic size={18} />
                  </button>
                </ConversationHeader.Actions>
              </ConversationHeader>

              <MessageList
                scrollBehavior="smooth"
                className="bg-gray-50"
                typingIndicator={isLoading ? 
                  <div className="flex items-center p-4 bg-white rounded-lg shadow">
                    <FiLoader className="animate-spin mr-2 text-purple-600" />
                    <span className="text-purple-600">AI is thinking...</span>
                  </div> 
                  : undefined}
              >
                {messages.length <= 2 ? (
                  <div className="h-full flex flex-col items-center justify-center text-center p-8">
                    <div className="mb-6">
                      <div className="mx-auto bg-gradient-to-r from-purple-100 to-pink-100 w-16 h-16 rounded-full flex items-center justify-center">
                        <FiZap className="h-8 w-8 text-purple-600" />
                      </div>
                    </div>
                    <h3 className="text-xl font-semibold text-gray-900 mb-2">Welcome to AI Todo Assistant!</h3>
                    <p className="text-gray-600 max-w-md">
                      I can help you manage your tasks using natural language. Try saying things like:
                    </p>
                    
                    {/* Suggested prompts */}
                    <div className="mt-6 grid grid-cols-1 md:grid-cols-2 gap-3 w-full max-w-lg">
                      {suggestedPrompts.map((prompt, index) => (
                        <button
                          key={index}
                          onClick={() => handleSuggestedPromptClick(prompt)}
                          className="text-left p-3 bg-white border border-gray-200 rounded-lg hover:bg-purple-50 hover:border-purple-300 transition-colors text-gray-700 text-sm"
                        >
                          {prompt}
                        </button>
                      ))}
                    </div>
                    
                    <div className="mt-8 pt-6 border-t border-gray-200 w-full max-w-md">
                      <h4 className="font-medium text-gray-900 mb-3">Or try these commands:</h4>
                      <ul className="space-y-2 text-left">
                        <li className="flex items-start">
                          <FiPlus className="text-green-500 mt-1 mr-2 flex-shrink-0" />
                          <span><strong>Add:</strong> "Create a task to prepare presentation"</span>
                        </li>
                        <li className="flex items-start">
                          <FiEdit2 className="text-blue-500 mt-1 mr-2 flex-shrink-0" />
                          <span><strong>Update:</strong> "Change the deadline of the report task to Friday"</span>
                        </li>
                        <li className="flex items-start">
                          <FiCheck className="text-green-500 mt-1 mr-2 flex-shrink-0" />
                          <span><strong>Complete:</strong> "Mark the shopping task as done"</span>
                        </li>
                        <li className="flex items-start">
                          <FiTrash2 className="text-red-500 mt-1 mr-2 flex-shrink-0" />
                          <span><strong>Delete:</strong> "Remove the old task"</span>
                        </li>
                      </ul>
                    </div>
                  </div>
                ) : (
                  messages.map((message) => (
                    message.id.startsWith('welcome') ? null : ( // Skip welcome messages in the main display after initial load
                      <div
                        key={message.id}
                        className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}
                      >
                        <div className={`max-w-[80%] ${message.sender === 'user' ? 'mr-2' : 'ml-2'}`}>
                          <div
                            className={`p-4 rounded-2xl ${
                              message.sender === 'user'
                                ? 'bg-gradient-to-r from-purple-600 to-pink-600 text-white rounded-tr-none'
                                : 'bg-white text-gray-800 border border-gray-200 rounded-tl-none'
                            }`}
                          >
                            <p className="whitespace-pre-wrap">{message.text}</p>
                          </div>
                          <div className={`flex items-center mt-1 text-xs text-gray-500 ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}>
                            <span>{message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}</span>
                            {message.sender === 'user' && message.status && (
                              <span className="ml-1">
                                {message.status === 'sending' && <FiSend className="text-gray-400" />}
                                {message.status === 'delivered' && <FiCheck className="text-blue-500" />}
                                {message.status === 'read' && <FiCheckCircle className="text-blue-500" />}
                              </span>
                            )}
                          </div>
                        </div>
                      </div>
                    )
                  )).filter(Boolean) // Remove null values
                )}
                <div ref={messagesEndRef} />
              </MessageList>

              <MessageInput
                placeholder="Type your task command or click the mic to speak..."
                onSend={handleSendMessage}
                attachButton={false}
                onChange={(val) => setInputValue(val)}
                value={inputValue}
                sendButton={
                  <button
                    onClick={() => handleSendMessage()}
                    disabled={!inputValue.trim() || isLoading}
                    className="bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white rounded-full p-3 font-medium shadow-md transition-all duration-200 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center"
                  >
                    {isLoading ? <FiLoader className="animate-spin" /> : <FiSend size={18} />}
                  </button>
                }
              >
                <div className="flex items-center space-x-2">
                  <button
                    onClick={handleVoiceToggle}
                    className={`p-2 rounded-full ${isVoiceActive ? 'bg-red-100 text-red-600' : 'bg-gray-100 text-gray-600'} hover:bg-opacity-80 transition-colors`}
                    title={isVoiceActive ? "Stop listening" : "Start voice input"}
                  >
                    <FiMic size={18} />
                  </button>

                  {voiceTranscript && (
                    <div className="flex items-center bg-blue-50 border border-blue-200 rounded-lg px-3 py-2 text-sm text-blue-700">
                      <span>{voiceTranscript}</span>
                      <button
                        onClick={() => setVoiceTranscript('')}
                        className="ml-2 text-blue-500 hover:text-blue-700"
                      >
                        <FiX size={16} />
                      </button>
                    </div>
                  )}
                </div>
              </MessageInput>
            </ChatContainer>
          </MainContainer>

          {/* Voice Status Indicator */}
          {isVoiceActive && (
            <div className="mt-3 flex items-center justify-center bg-blue-50 border border-blue-200 rounded-lg p-3">
              <div className="flex items-center">
                <div className="flex space-x-1 mr-3">
                  <div className="w-2 h-2 bg-red-500 rounded-full animate-pulse"></div>
                  <div className="w-2 h-2 bg-red-500 rounded-full animate-pulse delay-100"></div>
                  <div className="w-2 h-2 bg-red-500 rounded-full animate-pulse delay-200"></div>
                </div>
                <span className="text-blue-700 font-medium">Listening... Speak now</span>
                <button
                  onClick={handleVoiceToggle}
                  className="ml-4 bg-red-500 hover:bg-red-600 text-white px-3 py-1 rounded-lg text-sm flex items-center"
                >
                  <FiX size={14} className="mr-1" /> Stop
                </button>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default ChatPage;