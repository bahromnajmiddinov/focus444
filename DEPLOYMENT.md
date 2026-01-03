# Deployment Guide

## Quick Start with Docker

### Prerequisites
- Docker and Docker Compose installed
- Git

### Development Environment

1. **Clone and setup**
```bash
git clone <repository-url>
cd <repository-name>
```

2. **Create environment files**
```bash
# Backend
cp backend/.env.example backend/.env

# Frontend  
cp frontend/.env.example frontend/.env
```

3. **Start all services**
```bash
docker-compose up -d
```

4. **Run migrations**
```bash
docker-compose exec backend python manage.py migrate
docker-compose exec backend python manage.py createsuperuser
```

5. **Access the application**
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- Admin Panel: http://localhost:8000/admin
- API Docs: http://localhost:8000/api/docs

## Production Deployment

### Backend Deployment (Railway/Render)

#### Railway
1. Connect your GitHub repository
2. Set environment variables:
```
DATABASE_URL=<railway-postgres-url>
REDIS_URL=<railway-redis-url>
SECRET_KEY=<generate-secure-key>
DEBUG=False
ALLOWED_HOSTS=your-domain.com
```
3. Add build command: `pip install -r requirements.txt`
4. Add start command: `python manage.py migrate && gunicorn config.wsgi:application`

#### Render
1. Create new Web Service
2. Connect GitHub repository
3. Set build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
4. Set start command: `python manage.py migrate && gunicorn config.wsgi:application`
5. Add PostgreSQL database
6. Add Redis instance
7. Set environment variables (same as Railway)

### Frontend Deployment (Vercel)

1. **Connect Repository**
   - Go to Vercel dashboard
   - Import your GitHub repository
   - Select the `frontend` directory

2. **Configure Build Settings**
   - Framework Preset: Vite
   - Build Command: `npm run build`
   - Output Directory: `dist`
   - Install Command: `npm install`

3. **Environment Variables**
```
VITE_API_URL=https://your-backend-domain.com
VITE_WS_URL=wss://your-backend-domain.com
```

4. **Deploy**
   - Click "Deploy"
   - Vercel will automatically deploy on every push to main branch

### Celery Workers (Background Tasks)

For production, you need separate services for Celery workers:

#### Railway/Render
1. Create a new worker service
2. Set start command: `celery -A config worker -l info`
3. Create another service for beat scheduler
4. Set start command: `celery -A config beat -l info`
5. Use same environment variables as backend

### Database Migrations

After deployment, run migrations:
```bash
# Railway
railway run python manage.py migrate

# Render
render run python manage.py migrate

# Or via web service shell
python manage.py migrate
```

## Environment Variables Reference

### Backend Required Variables
```env
SECRET_KEY=<your-secret-key>
DEBUG=False
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
DATABASE_URL=postgresql://user:pass@host:port/dbname
REDIS_URL=redis://host:port/0
CORS_ALLOWED_ORIGINS=https://your-frontend-domain.com
```

### Backend Optional Variables
```env
ANTHROPIC_API_KEY=<for-ai-features>
AWS_ACCESS_KEY_ID=<for-s3-storage>
AWS_SECRET_ACCESS_KEY=<for-s3-storage>
AWS_STORAGE_BUCKET_NAME=<for-s3-storage>
```

### Frontend Variables
```env
VITE_API_URL=https://your-backend-domain.com
VITE_WS_URL=wss://your-backend-domain.com
```

## Post-Deployment Checklist

- [ ] Database migrations completed
- [ ] Static files collected
- [ ] Superuser created
- [ ] CORS origins configured
- [ ] SSL/HTTPS enabled
- [ ] Environment variables set
- [ ] Celery workers running
- [ ] Redis connected
- [ ] Database backups configured
- [ ] Monitoring setup (optional)
- [ ] Error tracking setup (optional)

## Scaling Considerations

### Database
- Use managed PostgreSQL (Railway/Render/AWS RDS)
- Enable connection pooling
- Set up regular backups
- Monitor query performance

### Caching
- Use managed Redis
- Implement cache warming
- Set appropriate TTLs

### Backend
- Increase Gunicorn workers
- Enable horizontal scaling
- Use load balancer if needed

### Frontend
- Vercel handles CDN automatically
- Enable edge caching
- Optimize bundle size

## Monitoring & Logging

### Recommended Tools
- **Error Tracking**: Sentry
- **Logging**: Papertrail, Loggly
- **Uptime**: UptimeRobot
- **Analytics**: PostHog, Plausible

### Django Logging
Configure in `settings.py`:
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
}
```

## Backup Strategy

### Database Backups
```bash
# Manual backup
pg_dump $DATABASE_URL > backup.sql

# Restore
psql $DATABASE_URL < backup.sql
```

### Automated Backups
- Railway/Render provide automatic daily backups
- Set up additional S3 backups for critical data

## Security Best Practices

- [ ] Use environment variables for secrets
- [ ] Enable HTTPS/SSL
- [ ] Set secure CORS origins
- [ ] Use strong SECRET_KEY
- [ ] Enable CSRF protection
- [ ] Implement rate limiting
- [ ] Regular security updates
- [ ] Database encryption at rest

## Troubleshooting

### Common Issues

**Database Connection Errors**
- Check DATABASE_URL format
- Verify database is accessible
- Check connection limits

**Static Files Not Loading**
- Run `collectstatic` command
- Check STATIC_ROOT settings
- Verify storage configuration

**CORS Errors**
- Add frontend domain to CORS_ALLOWED_ORIGINS
- Check protocol (http vs https)
- Verify credentials settings

**Celery Not Processing Tasks**
- Check Redis connection
- Verify worker is running
- Check Celery logs

## Support

For issues, check:
1. Application logs
2. Database logs
3. Redis logs
4. Celery logs

## Cost Estimation

### Development (Free Tier)
- Railway: Free tier available
- Render: Free tier available
- Vercel: Free for personal projects

### Production (Estimated Monthly)
- Railway Starter: ~$5-20
- Render Starter: ~$7-25
- Vercel Pro: ~$20
- Total: ~$32-65/month

### Scale (Higher Traffic)
- Database: ~$25-100
- Backend: ~$25-100
- Redis: ~$10-30
- Frontend: Scales with Vercel
- Total: ~$60-230/month
