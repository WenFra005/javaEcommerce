FROM maven:3.10.0-amazoncorretto-25-alpine AS build
RUN apk upgrade --no-cache
WORKDIR /app
COPY pom.xml .
RUN for attempt in 1 2 3; do \
        mvn dependency:go-offline -q && exit 0; \
        if [ "$attempt" -lt 3 ]; then \
            sleep "$((attempt * 10))"; \
        fi; \
    done; \
    exit 1
COPY src ./src
RUN mvn clean package -DskipTests -q

FROM amazoncorretto:26-alpine-jdk AS jre-builder
WORKDIR /app
RUN apk upgrade --no-cache && apk add --no-cache binutils
COPY --from=build /app/target/user-service.jar /app.jar
RUN jlink --add-modules java.base,java.logging,java.management,java.sql,java.scripting,java.xml,java.prefs,java.naming,java.net.http,java.desktop,java.security.jgss,java.instrument,java.compiler,jdk.crypto.ec,jdk.unsupported \
    --strip-debug \
    --compress=2 \
    --no-header-files \
    --no-man-pages \
    --output /custom-jre
FROM alpine:3.25
RUN apk upgrade --no-cache
RUN addgroup -S appgroup && adduser -S appuser -G appgroup
ENV JAVA_HOME=/opt/jre
ENV PATH="${JAVA_HOME}/bin:${PATH}"
COPY --from=jre-builder --chown=appuser:appgroup /custom-jre /opt/jre
COPY --from=build --chown=appuser:appgroup /app/target/user-service.jar /app.jar
USER appuser
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "/app.jar"]
