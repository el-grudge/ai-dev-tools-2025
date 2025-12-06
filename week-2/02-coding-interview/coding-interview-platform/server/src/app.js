import express from 'express'
import cors from 'cors'
import { config } from './config/index.js'
import { errorHandler, notFound } from './middleware/errorHandler.js'

import healthRoutes from './routes/health.js'
import roomRoutes from './routes/rooms.js'
import codeRoutes from './routes/code.js'
import sessionRoutes from './routes/sessions.js'

export const createApp = () => {
  const app = express()

  app.use(
    cors({
      origin: config.corsOrigin,
      credentials: true,
    })
  )

  app.use(express.json())
  app.use(express.urlencoded({ extended: true }))

  const apiRouter = express.Router()
  apiRouter.use('/health', healthRoutes)
  apiRouter.use('/rooms', roomRoutes)
  apiRouter.use('/code', codeRoutes)
  apiRouter.use('/sessions', sessionRoutes)

  app.use('/api/v1', apiRouter)

  app.use(notFound)
  app.use(errorHandler)

  return app
}
