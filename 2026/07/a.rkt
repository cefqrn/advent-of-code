#!/usr/bin/env -S bash -c 'nix run nixpkgs/26.11#racket -- a.rkt'

;; https://docs.racket-lang.org/
;; https://learnxinyminutes.com/racket/

#lang racket

(require math/array)
(require math/matrix)

(define (enumerate l)
  (map (lambda (i x) (cons i x)) (range (length l)) l))

(define input-string
  (with-input-from-file "input" port->string))

(define variables
  (append-map
    (lambda (x) (list (string-append x ".x") (string-append x ".y")))
    (remove-duplicates (regexp-match* (regexp "[A-Z]+") input-string))))

(define variable-to-i
  (make-hash (map (lambda (x) (cons (cdr x) (car x))) (enumerate variables))))

(define (string->coords s)
  (map string->number (string-split s ",")))

(define row-length
  (+ 1 (length variables)))
(define (make-row)
  (array->mutable-array (make-array (vector row-length) 0)))

(define (fill-row c . d)
  (define row (make-row))
  (for-each (lambda (k)
    (array-set! row (vector (hash-ref variable-to-i (car k))) (cdr k))) d)
  (array-set! row (vector (- row-length 1)) c)
  row)

(define (row-at p coord) (fill-row coord (cons p 1)))
(define (row-from p q coord) (fill-row coord (cons p 1) (cons q -1)))
(define (row-between p a b) (fill-row 0 (cons p 2) (cons a -1) (cons b -1)))

(define rows
  (append-map
    (lambda (x)
      (match (string-split x " ")
        [(list p "is" "at" coords)
          (let ((coords (string->coords coords)))
            (list
              (row-at (string-append p ".x") (car  coords))
              (row-at (string-append p ".y") (cadr coords))))]
        [(list p "is" coords "from" q)
          (let ((coords (string->coords coords)))
            (list
              (row-from (string-append p ".x") (string-append q ".x") (car  coords))
              (row-from (string-append p ".y") (string-append q ".y") (cadr coords))))]
        [(list p "is" "between" a "and" b)
          (list
            (row-between (string-append p ".x") (string-append a ".x") (string-append b ".x"))
            (row-between (string-append p ".y") (string-append a ".y") (string-append b ".y")))]))
    (string-split input-string "\n")))

(define-values (solution missing)
  (matrix-gauss-elim (array-list->array rows) #t #t))

(define (solution-index p)
  (define i (hash-ref variable-to-i p))
  (define offset (length (filter (lambda (j) (< j i)) missing)))
  (- i offset))

(define (solution-for p)
  (array-ref solution (vector (solution-index p) (- row-length 1))))

(display (format "~s,~s~n" (solution-for "SHOVEL.x") (solution-for "SHOVEL.y")))
(display (format "~s,~s~n" (solution-for "X.x") (solution-for "X.y")))
