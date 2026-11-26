# Adds the rdkafka PHP extension on top of nx-backend's local app image (built by ./air)
FROM nx-backend-app

USER root

ENV LIBRDKAFKA_VERSION="2.13.0"
RUN apk add --no-cache zlib openssl libsasl lz4-libs zstd-libs && \
    apk add --no-cache --virtual .librdkafka-build-deps \
        $PHPIZE_DEPS build-base cmake pkgconfig zlib-dev openssl-dev cyrus-sasl-dev \
        lz4-dev zstd-dev python3 && \
    curl -fsSL "https://github.com/confluentinc/librdkafka/archive/refs/tags/v${LIBRDKAFKA_VERSION}.tar.gz" \
        -o /tmp/librdkafka.tar.gz && \
    mkdir -p /tmp/librdkafka && \
    tar -xzf /tmp/librdkafka.tar.gz -C /tmp/librdkafka --strip-components=1 && \
    cd /tmp/librdkafka && \
    ./configure --prefix=/usr --disable-curl && \
    make -j"$(nproc)" && \
    make install && \
    cd / && \
    printf "\n" | pecl install rdkafka && \
    docker-php-ext-enable rdkafka && \
    rm -rf /tmp/librdkafka /tmp/librdkafka.tar.gz && \
    apk del .librdkafka-build-deps

RUN rm -f /tmp/xdebug.log
