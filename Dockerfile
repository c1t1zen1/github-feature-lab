# Tiny image that serves the lab site: about 5 MB, no root, no shell needed at runtime.
FROM busybox:1.38
LABEL org.opencontainers.image.description="GitHub Feature Lab site served by busybox httpd"
COPY site/ /www/
RUN adduser -D -H web
USER web
EXPOSE 8080
CMD ["httpd", "-f", "-v", "-p", "8080", "-h", "/www"]
