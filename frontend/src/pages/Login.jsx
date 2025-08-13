import React, { useState } from 'react'
import { login } from '../lib/api'

export default function Login(){
  const [username,setUsername]=useState('')
  const [password,setPassword]=useState('')
  const [err,setErr]=useState('')
  async function submit(e){
    e.preventDefault()
    try{
      await login(username,password)
      window.location.href = '/'
    }catch(e){ setErr('Identifiants invalides') }
  }
  return (
    <div className='min-h-screen flex items-center justify-center'>
      <form onSubmit={submit} className='card w-full max-w-sm space-y-3'>
        <h2 className='text-xl font-semibold'>Connexion</h2>
        <input className='input' placeholder='Utilisateur' value={username} onChange={e=>setUsername(e.target.value)}/>
        <input className='input' placeholder='Mot de passe' type='password' value={password} onChange={e=>setPassword(e.target.value)}/>
        {err && <div className='text-red-600 text-sm'>{err}</div>}
        <button className='btn btn-primary w-full'>Se connecter</button>
      </form>
    </div>
  )
}
