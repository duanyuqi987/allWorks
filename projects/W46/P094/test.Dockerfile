FROM ghcr.io/coollabsio/coolify@sha256:2a6d994513284cae8b5d8a07ae02f981d78fd286e096a0157a2fd38e482191f4 AS coolify

FROM coolify AS extract
USER root
COPY php84-sockets-8.4.29-r0.apk /tmp/php84-sockets.apk
RUN echo '548d2167de0ee25727d8b96f4de7cc01162f665b258fbae7321ac892646f520e  /tmp/php84-sockets.apk' | sha256sum -c - \
    && apk verify /tmp/php84-sockets.apk \
    && mkdir /tmp/php84-sockets \
    && apk extract --destination /tmp/php84-sockets /tmp/php84-sockets.apk \
    && echo 'ea0bdb97f865225ebf062c5edf4e29ad7ab6ee728c4e577235cb0f0b969abc54  /tmp/php84-sockets/usr/lib/php84/modules/sockets.so' | sha256sum -c -

FROM coolify
USER root
COPY --from=extract /tmp/php84-sockets/usr/lib/php84/modules/sockets.so /usr/local/lib/php/extensions/no-debug-non-zts-20240924/sockets.so
RUN test "$(php-config --version)" = 8.4.29 \
    && printf 'extension=sockets\n' > "$(php-config --ini-dir)/20-p094-sockets.ini" \
    && php --ri sockets
USER www-data
