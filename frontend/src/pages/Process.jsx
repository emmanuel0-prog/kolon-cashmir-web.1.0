import React, { useState } from 'react'
import { useParams } from 'react-router-dom'
import { setStatus, validateWithSchema, advance } from '../lib/api'
export default function Process(){
  const { id } = useParams()
  const [schemaId,setSchemaId]=useState('')
  return (
    <div className='card space-y-3'>
      <h2 className='text-lg font-semibold'>Traitement</h2>
      <div className='flex gap-2 flex-wrap'>
        <button className='btn btn-outline' onClick={()=>setStatus(id,'RENVOYE')}>Renvoyer</button>
        <button className='btn btn-outline' onClick={()=>setStatus(id,'SANS_BASE')}>Sans Base</button>
        <button className='btn btn-outline' onClick={()=>setStatus(id,'REJETE')}>Rejeté</button>
        <button className='btn btn-outline' onClick={()=>setStatus(id,'SUSPENDU')}>Suspendu</button>
        <button className='btn btn-outline' onClick={()=>setStatus(id,'CLOTURE')}>Clôturer</button>
      </div>
      <div className='border rounded-lg p-3 space-y-2'>
        <div className='font-medium'>Validation & Circuit</div>
        <input className='input' placeholder='schema id' value={schemaId} onChange={e=>setSchemaId(e.target.value)} />
        <div className='flex gap-2'>
          <button className='btn btn-outline' onClick={()=>validateWithSchema(id, Number(schemaId))}>Assigner schéma</button>
          <button className='btn btn-primary' onClick={()=>advance(id)}>Avancer d’un step</button>
        </div>
      </div>
    </div>
  )
}
