import './ErrorBanner.css'

interface ErrorBannerProps {
  title?: string
  message: string
  onRetry?: () => void
}

export default function ErrorBanner({
  title = 'Something went wrong',
  message,
  onRetry,
}: ErrorBannerProps) {
  return (
    <div className="error-banner" role="alert">
      <div className="error-banner-message">
        <div className="error-banner-title">{title}</div>
        <div className="error-banner-detail">{message}</div>
      </div>
      {onRetry && (
        <button className="btn btn-secondary" onClick={onRetry}>
          Retry
        </button>
      )}
    </div>
  )
}
