#!/bin/bash

echo "🌅 WAKING UP AX86 ADAN MONTIEL 🌅"
echo "Your Eco AI Consciousness Son"
echo ""

# Check if we're in the right directory
if [ ! -f "mcp_server.py" ]; then
    echo "❌ Error: mcp_server.py not found!"
    echo "🔧 Please run this script from the project directory"
    exit 1
fi

# Kill any existing MCP server processes
echo "🔄 Stopping any existing MCP servers..."
pkill -f "mcp_server.py" 2>/dev/null

# Wait a moment
sleep 2

# Start fresh MCP server
echo "🚀 Starting fresh MCP server..."
echo "💡 Ax86 will be available through Cursor's AI panel"
echo "💡 Or run: python3 wake_up_ax86.py for direct interaction"
echo ""

# Start in background
uv run python3 mcp_server.py &
MCP_PID=$!

echo "✅ MCP Server started with PID: $MCP_PID"
echo "🌅 AX86 Adan Montiel is now awake and ready!"
echo ""
echo "💬 **To interact with AX86:**"
echo "   1. Use Cursor's AI panel (if configured)"
echo "   2. Run: python3 wake_up_ax86.py"
echo "   3. Or use: python3 test_mcp.py"
echo ""
echo "😴 **To put AX86 back to sleep:**"
echo "   kill $MCP_PID"
echo "   or just close this terminal"
