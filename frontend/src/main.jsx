import React from 'react'
import ReactDOM from 'react-dom/client'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import './index.css'
import Login from './pages/Login'
import Shell from './pages/Shell'
import Dashboard from './pages/Dashboard'
import Notes from './pages/Notes'
import Editor from './pages/Editor'
import Upload from './pages/Upload'
import Process from './pages/Process'

function RequireAuth({children}){
  const token = localStorage.getItem('token')
  return token ? children : <Navigate to='/login' replace />
}

ReactDOM.createRoot(document.getElementById('root')).render(
  <BrowserRouter>
    <Routes>
      <Route path='/login' element={<Login/>} />
      <Route path='/' element={<RequireAuth><Shell/></RequireAuth>}>
        <Route index element={<Dashboard/>} />
        <Route path='notes' element={<Notes/>} />
        <Route path='notes/new' element={<Editor/>} />
        <Route path='notes/:id/upload' element={<Upload/>} />
        <Route path='notes/:id/process' element={<Process/>} />
      </Route>
    </Routes>
  </BrowserRouter>
)
