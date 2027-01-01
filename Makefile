CFLAGS = -std=c11 -Wall -Wextra -Werror -pedantic
meter: cli.c meter.c meter.h
	$(CC) $(CFLAGS) cli.c meter.c -lm -o meter

test_meter: test_meter.c meter.c meter.h
	$(CC) $(CFLAGS) test_meter.c meter.c -lm -o test_meter

.PHONY: test clean sanitize
test: meter test_meter
	./test_meter
	python3 -m unittest

sanitize:
	$(MAKE) clean
	$(MAKE) test CFLAGS="$(CFLAGS) -fsanitize=undefined -fno-sanitize-recover=all"

clean:
	rm -f meter test_meter
