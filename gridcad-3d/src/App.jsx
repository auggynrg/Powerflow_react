import { Canvas } from '@react-three/fiber'
import { OrbitControls, Text, Sky } from '@react-three/drei'
import { useState } from 'react'
import './App.css'

function Pole({ position, status = 'normal' }) {
  const color = status === 'outage' ? '#ef4444' : status === 'warning' ? '#f59e0b' : '#22c55e'
  
  return (
    <group position={position}>
      {/* Pole */}
      <mesh position={[0, 2, 0]}>
        <cylinderGeometry args={[0.15, 0.2, 4, 8]} />
        <meshStandardMaterial color="#64748b" />
      </mesh>
      {/* Equipment */}
      <mesh position={[0, 4.2, 0]}>
        <boxGeometry args={[0.8, 0.6, 0.8]} />
        <meshStandardMaterial color={color} />
      </mesh>
    </group>
  )
}

function Line({ start, end }) {
  const points = [start, end]
  return (
    <line>
      <bufferGeometry>
        <bufferAttribute
          attach="attributes-position"
          count={2}
          array={new Float32Array([...start, ...end])}
          itemSize={3}
        />
      </bufferGeometry>
      <lineBasicMaterial color="#94a3b8" linewidth={3} />
    </line>
  )
}

function App() {
  const [selected, setSelected] = useState(null)
  const [outageMode, setOutageMode] = useState(false)

  return (
    <div style={{ width: '100vw', height: '100vh', background: '#0a0f1a' }}>
      {/* UI Overlay */}
      <div style={{
        position: 'absolute', top: 20, left: 20, zIndex: 10,
        background: 'rgba(15,23,42,0.9)', padding: 20, borderRadius: 16,
        color: 'white', width: 300
      }}>
        <h2 style={{ margin: 0 }}>GridCAD 3D</h2>
        <p style={{ color: '#94a3b8', fontSize: 14 }}>Outage Management System</p>
        
        <button 
          onClick={() => setOutageMode(!outageMode)}
          style={{
            width: '100%', padding: 12, marginTop: 16,
            background: outageMode ? '#ef4444' : '#3b82f6',
            border: 'none', borderRadius: 12, color: 'white', cursor: 'pointer'
          }}
        >
          {outageMode ? 'Clear Outage View' : 'Simulate Outage'}
        </button>

        {selected && (
          <div style={{ marginTop: 20, padding: 12, background: '#1e293b', borderRadius: 12 }}>
            <strong>{selected}</strong>
            <div style={{ fontSize: 13, color: '#94a3b8' }}>Click poles to inspect</div>
          </div>
        )}
      </div>

      {/* 3D Scene */}
      <Canvas camera={{ position: [15, 12, 15], fov: 50 }}>
        <ambientLight intensity={0.6} />
        <directionalLight position={[10, 20, 10]} intensity={1.2} />
        <Sky sunPosition={[100, 20, 100]} />
        
        {/* Ground */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]}>
          <planeGeometry args={[60, 60]} />
          <meshStandardMaterial color="#1e293b" />
        </mesh>

        {/* Network */}
        <Pole position={[-6, 0, -4]} status={outageMode ? 'outage' : 'normal'} />
        <Pole position={[-2, 0, -2]} status={outageMode ? 'warning' : 'normal'} />
        <Pole position={[2, 0, 0]} />
        <Pole position={[6, 0, 2]} />
        <Pole position={[3, 0, 5]} />
        
        {/* Simple lines between poles */}
        <Line start={[-6, 4, -4]} end={[-2, 4, -2]} />
        <Line start={[-2, 4, -2]} end={[2, 4, 0]} />
        <Line start={[2, 4, 0]} end={[6, 4, 2]} />
        <Line start={[2, 4, 0]} end={[3, 4, 5]} />

        <OrbitControls />
      </Canvas>
    </div>
  )
}

export default App