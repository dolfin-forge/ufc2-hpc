# Code generation format strings for UFC (Unified Form-assembly Code) v. 2.2.0.
# This code is released into the public domain.
#
# The FEniCS Project (http://www.fenicsproject.org/) 2006-2013.

form_combined = """\
/// This class defines the interface for the assembly of the global
/// tensor corresponding to a form with r + n arguments, that is, a
/// mapping
///
///     a : V1 x V2 x ... Vr x W1 x W2 x ... x Wn -> R
///
/// with arguments v1, v2, ..., vr, w1, w2, ..., wn. The rank r
/// global tensor A is defined by
///
///     A = a(V1, V2, ..., Vr, w1, w2, ..., wn),
///
/// where each argument Vj represents the application to the
/// sequence of basis functions of Vj and w1, w2, ..., wn are given
/// fixed functions (coefficients).

class %(classname)s: public ufc::form< %(classname)s >
{%(members)s
public:
  using form_type     = %(classname)s;
  using ufc_form_type = ufc::finite_element< %(classname)s >;

  using finite_element_types          = std::tuple< %(create_finite_element)s >;
  using dofmap_types                  = std::tuple< %(create_dofmap)s >;
  using cell_integral_types           = std::tuple< %(create_cell_integral)s >;
  using exterior_facet_integral_types = std::tuple< %(create_exterior_facet_integral)s >;
  using interior_facet_integral_types = std::tuple< %(create_interior_facet_integral)s >;

public:

  /// Constructor
  %(classname)s(%(constructor_arguments)s)
    : ufc::form< %(classname)s >()%(initializer_list)s
  {
%(constructor)s
  }

  /// Destructor
  ~%(classname)s()
  {
%(destructor)s
  }

  /// Create a new finite element for argument function i
  template < unsigned int I >
  inline static auto create_finite_element() ->
    typename std::tuple_element< I, finite_element_types >::type *
  {
    using T = typename std::tuple_element< I, finite_element_types >::type;
    return new T;
  }

  /// Create a new dofmap for argument function i
  template < unsigned int I >
  inline static auto create_dofmap() ->
    typename std::tuple_element< I, dofmap_types >::type *
  {
    using T = typename std::tuple_element< I, dofmap_types >::type;
    return new T;
  }

  /// Create a new cell integral on sub domain i
  template < unsigned int I >
  inline static auto create_cell_integral() ->
    typename std::tuple_element< I, cell_integral_types >::type *
  {
    using T = typename std::tuple_element< I, cell_integral_types >::type;
    return new T;
  }

  /// Create a new exterior facet integral on sub domain i
  template < unsigned int I >
  inline static auto create_exterior_facet_integral() ->
    typename std::tuple_element< I, exterior_facet_integral_types >::type *
  {
    using T =
      typename std::tuple_element< I, exterior_facet_integral_types >::type;
    return new T;
  }

  /// Create a new interior facet integral on sub domain i
  template < unsigned int I >
  inline static auto create_interior_facet_integral() ->
    typename std::tuple_element< I, interior_facet_integral_types >::type *
  {
    using T = typename std::tuple_element< I, interior_facet_integral_types >::type;
    return new T;
  }

private:
  /// allow ufc_element_type to access private member functions
  friend ufc_form_type;

  /// Return a string identifying the form
  inline static constexpr const char * signature_impl()
  {
%(signature)s
  }

  /// Return the rank of the global tensor (r)
  inline static constexpr unsigned int rank_impl()
  {
%(rank)s
  }

  /// Return the number of coefficients (n)
  inline static constexpr unsigned int num_coefficients_impl()
  {
%(num_coefficients)s
  }

  /// Return the number of cell domains
  inline static constexpr unsigned int num_cell_integrals_impl()
  {
%(num_cell_domains)s
  }

  /// Return the number of exterior facet domains
  inline static constexpr unsigned int num_exterior_facet_integrals_impl()
  {
%(num_exterior_facet_domains)s
  }

  /// Return the number of interior facet domains
  inline static constexpr unsigned int num_interior_facet_integrals_impl()
  {
%(num_interior_facet_domains)s
  }
};
"""

form_header = """\
/// This class defines the interface for the assembly of the global
/// tensor corresponding to a form with r + n arguments, that is, a
/// mapping
///
///     a : V1 x V2 x ... Vr x W1 x W2 x ... x Wn -> R
///
/// with arguments v1, v2, ..., vr, w1, w2, ..., wn. The rank r
/// global tensor A is defined by
///
///     A = a(V1, V2, ..., Vr, w1, w2, ..., wn),
///
/// where each argument Vj represents the application to the
/// sequence of basis functions of Vj and w1, w2, ..., wn are given
/// fixed functions (coefficients).

class %(classname)s: public ufc::form< %(classname)s >
{%(members)s
public:
  using form_type     = %(classname)s;
  using ufc_form_type = ufc::finite_element< %(classname)s >;

  using finite_element_types          = typename TODO; // %(create_finite_element)s
  using dofmap_types                  = typename TODO; // %(create_dofmap)s
  using cell_integral_types           = typename TODO; // %(create_cell_integral)s
  using exterior_facet_integral_types = typename TODO; // %(create_exterior_facet_integral)s
  using interior_facet_integral_types = typename TODO; // %(create_interior_facet_integral)s

public:

  /// Constructor
  %(classname)s(%(constructor_arguments)s)
    : ufc::form< %(classname)s >()%(initializer_list)s
  {
%(constructor)s
  }

  /// Destructor
  ~%(classname)s()
  {
%(destructor)s
  }

  /// Create a new finite element for argument function i
  template < unsigned int I >
  inline static auto create_finite_element() ->
    typename std::tuple_element< I, finite_element_types >::type *
  {
    using T = typename std::tuple_element< I, finite_element_types >::type;
    return new T;
  }

  /// Create a new dofmap for argument function i
  template < unsigned int I >
  inline static auto create_dofmap() ->
    typename std::tuple_element< I, dofmap_types >::type *
  {
    using T = typename std::tuple_element< I, dofmap_types >::type;
    return new T;
  }

  /// Create a new cell integral on sub domain i
  template < unsigned int I >
  inline static auto create_cell_integral() ->
    typename std::tuple_element< I, cell_integral_types >::type *
  {
    using T = typename std::tuple_element< I, cell_integral_types >::type;
    return new T;
  }

  /// Create a new exterior facet integral on sub domain i
  template < unsigned int I >
  inline static auto create_exterior_facet_integral() ->
    typename std::tuple_element< I, exterior_facet_integral_types >::type *
  {
    using T =
      typename std::tuple_element< I, exterior_facet_integral_types >::type;
    return new T;
  }

  /// Create a new interior facet integral on sub domain i
  template < unsigned int I >
  inline static auto create_interior_facet_integral() ->
    typename std::tuple_element< I, interior_facet_integral_types >::type *
  {
    using T = typename std::tuple_element< I, interior_facet_integral_types >::type;
    return new T;
  }

private:
  /// allow ufc_element_type to access private member functions
  friend ufc_form_type;

  /// Return a string identifying the form
  inline static constexpr const char * signature_impl()
  {
%(signature)s
  }

  /// Return the rank of the global tensor (r)
  inline static constexpr unsigned int rank_impl()
  {
%(rank)s
  }

  /// Return the number of coefficients (n)
  inline static constexpr unsigned int num_coefficients_impl()
  {
%(num_coefficients)s
  }

  /// Return the number of cell domains
  inline static constexpr unsigned int num_cell_integrals_impl()
  {
%(num_cell_domains)s
  }

  /// Return the number of exterior facet domains
  inline static constexpr unsigned int num_exterior_facet_integrals_impl()
  {
%(num_exterior_facet_domains)s
  }

  /// Return the number of interior facet domains
  inline static constexpr unsigned int num_interior_facet_integrals_impl()
  {
%(num_interior_facet_domains)s
  }
};
"""

form_implementation = """\
"""
