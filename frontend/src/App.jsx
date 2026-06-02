import { useState, useEffect, useRef } from 'react';
import { Send, BrainCircuit, Activity, Database, Cpu } from 'lucide-react';
import * as d3 from 'd3';

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [status, setStatus] = useState({ cpu_percent: 0, memory_percent: 0, status: 'Connecting...' });
  const ws = useRef(null);
  const svgRef = useRef(null);

  useEffect(() => {
    // Setup WebSocket
    ws.current = new WebSocket('ws://localhost:8000/api/chat/ws');

    ws.current.onopen = () => {
      console.log('WebSocket Connected');
      setStatus(prev => ({ ...prev, status: 'Online' }));
    };

    ws.current.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setMessages(prev => [...prev, { role: 'assistant', content: data.response }]);
    };

    ws.current.onclose = () => {
      console.log('WebSocket Disconnected');
      setStatus(prev => ({ ...prev, status: 'Offline' }));
    };

    // Fetch System Status
    const fetchStatus = async () => {
      try {
        const res = await fetch('http://localhost:8000/api/system/status');
        if (res.ok) {
          const data = await res.json();
          setStatus(data);
        }
      } catch (e) {
        console.error('Failed to fetch status');
      }
    };

    fetchStatus();
    const statusInterval = setInterval(fetchStatus, 5000);

    return () => {
      if (ws.current) ws.current.close();
      clearInterval(statusInterval);
    };
  }, []);

  useEffect(() => {
    // Basic D3 Force Graph for Memory Visualization
    if (!svgRef.current) return;

    const width = 300;
    const height = 300;

    const svg = d3.select(svgRef.current)
      .attr('width', width)
      .attr('height', height);

    svg.selectAll('*').remove();

    const nodes = [
      { id: 'Core', group: 1 },
      { id: 'Memory', group: 2 },
      { id: 'Skills', group: 2 },
      { id: 'Vision', group: 3 }
    ];

    const links = [
      { source: 'Core', target: 'Memory' },
      { source: 'Core', target: 'Skills' },
      { source: 'Core', target: 'Vision' }
    ];

    const simulation = d3.forceSimulation(nodes)
      .force('link', d3.forceLink(links).id(d => d.id).distance(50))
      .force('charge', d3.forceManyBody().strength(-200))
      .force('center', d3.forceCenter(width / 2, height / 2));

    const link = svg.append('g')
      .selectAll('line')
      .data(links)
      .join('line')
      .attr('stroke', '#4b5563')
      .attr('stroke-opacity', 0.6)
      .attr('stroke-width', 2);

    const node = svg.append('g')
      .selectAll('circle')
      .data(nodes)
      .join('circle')
      .attr('r', 8)
      .attr('fill', d => d.id === 'Core' ? '#60a5fa' : '#34d399');

    const text = svg.append('g')
      .selectAll('text')
      .data(nodes)
      .join('text')
      .text(d => d.id)
      .attr('font-size', '10px')
      .attr('fill', '#9ca3af')
      .attr('dx', 12)
      .attr('dy', 4);

    simulation.on('tick', () => {
      link
        .attr('x1', d => d.source.x)
        .attr('y1', d => d.source.y)
        .attr('x2', d => d.target.x)
        .attr('y2', d => d.target.y);

      node
        .attr('cx', d => d.x)
        .attr('cy', d => d.y);

      text
        .attr('x', d => d.x)
        .attr('y', d => d.y);
    });

  }, []);

  const sendMessage = (e) => {
    e.preventDefault();
    if (!input.trim() || !ws.current) return;

    const msg = input.trim();
    setMessages(prev => [...prev, { role: 'user', content: msg }]);
    ws.current.send(msg);
    setInput('');
  };

  return (
    <div className="min-h-screen bg-gray-950 text-gray-100 flex p-6 font-sans">
      {/* Sidebar / Stats */}
      <div className="w-80 bg-gray-900 rounded-2xl border border-gray-800 p-6 flex flex-col gap-6 mr-6 shadow-2xl relative overflow-hidden">
        <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-blue-500 to-emerald-400"></div>

        <div>
          <h1 className="text-2xl font-bold flex items-center gap-3 tracking-tight">
            <BrainCircuit className="text-blue-400" />
            FRIDAY
          </h1>
          <p className="text-xs text-gray-500 mt-1 uppercase tracking-widest">Project Neuro-Surrogate</p>
        </div>

        <div className="space-y-4 flex-grow">
          <div className="bg-gray-800/50 rounded-xl p-4 border border-gray-700/50">
            <h3 className="text-sm text-gray-400 mb-3 flex items-center gap-2">
              <Activity size={16} /> System Status
            </h3>
            <div className="space-y-3">
              <div>
                <div className="flex justify-between text-xs mb-1">
                  <span>Status</span>
                  <span className={status.status === 'Online' ? 'text-emerald-400' : 'text-rose-400'}>{status.status}</span>
                </div>
              </div>
              <div>
                <div className="flex justify-between text-xs mb-1">
                  <span><Cpu size={12} className="inline mr-1"/> CPU</span>
                  <span>{status.cpu_percent}%</span>
                </div>
                <div className="w-full bg-gray-700 rounded-full h-1.5">
                  <div className="bg-blue-400 h-1.5 rounded-full" style={{ width: `${status.cpu_percent}%` }}></div>
                </div>
              </div>
              <div>
                <div className="flex justify-between text-xs mb-1">
                  <span><Database size={12} className="inline mr-1"/> Memory</span>
                  <span>{status.memory_percent}%</span>
                </div>
                <div className="w-full bg-gray-700 rounded-full h-1.5">
                  <div className="bg-emerald-400 h-1.5 rounded-full" style={{ width: `${status.memory_percent}%` }}></div>
                </div>
              </div>
            </div>
          </div>

          <div className="bg-gray-800/50 rounded-xl p-4 border border-gray-700/50 h-[300px] flex flex-col items-center justify-center">
            <h3 className="text-sm text-gray-400 w-full mb-2">Neural Graph</h3>
            <svg ref={svgRef}></svg>
          </div>
        </div>
      </div>

      {/* Main Chat Area */}
      <div className="flex-1 bg-gray-900 rounded-2xl border border-gray-800 flex flex-col shadow-2xl relative overflow-hidden">
        <div className="flex-1 p-6 overflow-y-auto space-y-6">
          {messages.length === 0 && (
            <div className="h-full flex flex-col items-center justify-center text-gray-500 gap-4">
              <BrainCircuit size={48} className="text-gray-700" />
              <p>System initialized. Ready for input.</p>
            </div>
          )}
          {messages.map((m, i) => (
            <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div className={`max-w-[80%] rounded-2xl px-5 py-3 ${
                m.role === 'user'
                  ? 'bg-blue-600/20 text-blue-100 border border-blue-500/30 rounded-br-none'
                  : 'bg-gray-800 text-gray-200 border border-gray-700 rounded-bl-none'
              }`}>
                {m.content}
              </div>
            </div>
          ))}
        </div>

        <div className="p-4 border-t border-gray-800 bg-gray-900/80 backdrop-blur-sm">
          <form onSubmit={sendMessage} className="flex gap-3">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Command Neuro-Surrogate..."
              className="flex-1 bg-gray-950 border border-gray-700 rounded-xl px-4 py-3 focus:outline-none focus:border-blue-500 text-gray-200 placeholder-gray-600"
            />
            <button
              type="submit"
              className="bg-blue-600 hover:bg-blue-500 text-white p-3 rounded-xl transition-colors flex items-center justify-center min-w-[56px]"
            >
              <Send size={20} />
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}

export default App;
