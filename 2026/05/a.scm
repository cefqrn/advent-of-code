#!/usr/bin/env -S bash -c 'nix run nixpkgs/26.11#chez -- --script a.scm <input'

;; https://en.wikipedia.org/wiki/Scheme_(programming_language)
;; https://en.wikibooks.org/wiki/Scheme_Programming
;; https://learnxinyminutes.com/scheme/


(define (accept-if p) (lambda () (if (p (peek-char)) (read-char) 'failed-to-parse)))
(define (accept c) (lambda () (if (eq? c (peek-char)) (read-char) 'failed-to-parse)))
(define (expect c) (lambda () (if (eq? c (peek-char)) (read-char) (lambda () error #f (string-append "missing expected character '" (make-string 1 c) "'")))))

(define (digit) (if (char-numeric? (peek-char)) (string->number (make-string 1 (read-char))) 'failed-to-parse))
(define (space) ((accept #\ )))

(define (fold f x l)
  (if (null? l) x
    (fold f (f x (car l)) (cdr l))))

(define (parser-or p q)
  (lambda ()
    (let ((r (p)))
      (if (eq? 'failed-to-parse r) (q) r))))

(define (parser-and-then p f)
  (lambda ()
    (let ((r (p)))
      (if (eq? 'failed-to-parse r) r ((f r))))))

(define (parser-keep-after p q) (parser-and-then p (lambda (_) q)))
(define (parser-keep-curr  p q) (parser-and-then p (lambda (r) (lambda () (q) r))))

(define (button-start) ((accept #\[)))
(define (button-end  ) ((expect #\])))
(define (button-around p)
  (parser-keep-after button-start
  (parser-keep-curr  p
                     button-end)))

(define (parser-wrap x) (lambda () x))

(define (button-define p t)
  ((parser-and-then p (lambda (r) (parser-wrap (cons t r))))))

(define (button-mul   ) (button-define (parser-keep-after (accept #\*) digit) 'mul))
(define (button-div   ) (button-define (parser-keep-after (accept #\/) digit) 'div))
(define (button-oct   ) (button-define (parser-keep-curr (accept #\o) (parser-keep-curr (expect #\c) (expect #\t))) 'oct))
(define (button-bksp  ) (button-define (parser-keep-curr (accept #\b) (parser-keep-curr (expect #\k) (parser-keep-curr (expect #\s) (expect #\p)))) 'bksp))
(define (button-append-or-swap)
  ((parser-and-then digit (lambda (from)
    (parser-or
      (parser-keep-after
        (accept #\-)
        (lambda () (button-define (parser-and-then (parser-keep-after (expect #\>) digit) (lambda (to)
          (parser-wrap (cons from to))))
          'swap)))
      (lambda () (button-define (parser-wrap from) 'append)))))))

(define (any-amount-of p) (parser-or (at-least-one p) (parser-wrap '())))
(define (at-least-one  p) (parser-and-then p (lambda (r) (lambda () (cons r ((any-amount-of p)))))))

(define (parser-optional p) (parser-or p (parser-wrap 'none)))

(define (parse-button)
  (button-around
    (parser-or button-append-or-swap
    (parser-or button-mul
    (parser-or button-div
    (parser-or button-oct
               button-bksp))))))

(define (from-digits digits)
  (fold (lambda (a b) (+ (* 10 a) b)) 0 (reverse digits)))

(define (to-digits base x)
  (let ((d (quotient x base)))
    (cons (modulo x base)
      (if (= 0 d) '() (to-digits base d)))))

(define (change-base base x)
  (from-digits (to-digits base x)))

(define (swap-digits x from to)
  (from-digits (reverse
    (let ((digits (to-digits 10 x)))
      (fold (lambda (a b) (cons (if (= from b) to b) a)) '() digits)))))

(define (flatmap f l)
  (fold (lambda (a b) (append a b)) '() (map f l)))

(define (evaluate button value)
  (cond
    ((eq? 'append (car button)) (+ (* 10 value) (cdr button)))
    ((eq? 'mul    (car button)) (* value (cdr button)))
    ((eq? 'div    (car button)) (quotient value (cdr button)))
    ((eq? 'swap   (car button)) (swap-digits value (car (cdr button)) (cdr (cdr button))))
    ((eq? 'oct    (car button)) (change-base 8 value))
    ((eq? 'bksp   (car button)) (quotient value 10))))

(define (reachable-from value)
  (map (lambda (button) (evaluate button value)) buttons))

(define (sum l)
  (fold + 0 l))

(define (filter p l)
  (fold (lambda (a b) (if (p b) (cons b a) a)) '() l))




(define buttons (with-input-from-file "input"
  (any-amount-of (parser-keep-after (parser-optional space) (parse-button)))))

(define seen (make-vector 10000 0))
(define (from-seen)
  (filter (lambda (x) (< 0 x)) (vector->list seen)))

(for-each (lambda (x) (vector-set! seen x x))
  (flatmap reachable-from (flatmap reachable-from (reachable-from 0))))
(define p1 (sum (vector->list seen)))

(display p1)
(newline)

(define (p2-loop prev)
  (for-each (lambda (x) (vector-set! seen x x))
    (filter (lambda (x) (> 10000 x)) (flatmap reachable-from (from-seen))))
  (let ((curr (sum (vector->list seen))))
    (if (= curr prev) curr (p2-loop curr))))
(define p2 (p2-loop p1))

(display p2)
(newline)
