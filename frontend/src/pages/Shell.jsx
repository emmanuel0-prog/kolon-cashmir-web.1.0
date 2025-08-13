import React from 'react'
import { Outlet, Link, useNavigate } from 'react-router-dom'

export default function Shell(){
  const nav = useNavigate()
  return (
    <div className='max-w-6xl mx-auto p-4'>
      <div className='flex items-center justify-between mb-6'>
        <h1 className='text-2xl font-semibold'>CASHMIR</h1>
        <div className='flex gap-2'>
          <Link to='/' className='btn btn-outline'>Dashboard</Link>
          <Link to='/notes' className='btn btn-outline'>Notes</Link>
          <button className='btn btn-primary' onClick={()=>{localStorage.removeItem('token'); nav('/login')}}>Déconnexion</button>
        </div>
      </div>
      <Outlet/>
    </div>
  )
}
