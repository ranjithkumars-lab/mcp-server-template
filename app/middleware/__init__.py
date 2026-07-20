"""
Middleware pipeline execution order:
Request -> Correlation ID -> Authentication -> Authorization -> Validation -> Audit -> Execution -> Metrics -> Logging -> Response
"""
