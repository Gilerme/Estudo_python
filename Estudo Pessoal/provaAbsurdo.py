def verificar_aprendizado_por_absurdo(acuracia_real):
    acuracia_boa_limiar = 0.80 
    
    modelo_aprendeu = True
    acuracia_esperada_boa = True 
    acuracia_observada_boa = acuracia_real >= acuracia_boa_limiar
    
    try:
        assert acuracia_esperada_boa == acuracia_observada_boa, "CONTRADIÇÃO! Acurácia ruim."
        print("Sem absurdo. A suposição inicial pode estar correta.")
        
    except AssertionError as e:
        print(f"Absurdo detectado: {e}")
        print("Conclusão: O modelo NÃO aprendeu os padrões (p = False).")

verificar_aprendizado_por_absurdo(acuracia_real=0.60)