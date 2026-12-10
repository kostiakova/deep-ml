import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    #pow_g = 0
#    pow_h = 0
#    try:
#        pow_g = g_coeffs[-3]
#    except IndexError:
#        pass
#    try:
#        pow_h = h_coeffs[-3]
#    except IndexError:
#        pass
#
#    
#    g = g_coeffs[-1] + x*g_coeffs[-2] + pow(x,2) * pow_g
#    h = h_coeffs[-1] + x*h_coeffs[-2] + pow(x,2) * pow_h
#    g_ = g_coeffs[-2] + pow_g * pow(x, (pow_g - 1))
#    h_ = h_coeffs[-2] + pow_h * pow(x, (pow_h - 1)) 
#
#    return ((g_ * h) - (h_ * g)) / pow(h, 2)
    def eval_poly_and_deriv(coeffs: list, x_val: float) -> tuple[float, float]:
        val = 0.0
        deriv = 0.0
        for c in coeffs:
            deriv = deriv * x_val + val
            val = val * x_val + c
        return val, deriv

    g, g_ = eval_poly_and_deriv(g_coeffs, x)
    h, h_ = eval_poly_and_deriv(h_coeffs, x)

    return (g_ * h - g * h_) / (h ** 2)