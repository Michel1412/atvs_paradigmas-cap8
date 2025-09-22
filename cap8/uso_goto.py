FOR I = 1 TO N
    IF NUM(I) = 0 
        THEN GOTO FIM_LOOP
    IF NUM(I) < 0 
        THEN GOTO PROXIMO
    IF NUM(I) MOD 2 = 0 
        THEN
            RESULTADO = NUM(I) * 2
            GOTO RETORNAR
    END IF

PROXIMO:
NEXT I

FIM_LOOP:
' código após o loop

RETORNAR:
PRINT RESULTADO