# Code generation format strings for UFC (Unified Form-assembly Code) v. 3.0.0.
# This code is released into the public domain.
#
# The FEniCS Project (http://www.fenicsproject.org/) 2006-2013.

finite_element_combined = """\
/// This class defines the interface for a finite element.

class %(classname)s : public ufc::finite_element< %(classname)s >
{%(members)s
public:
  using element_type      = %(classname)s;
  using ufc_element_type  = ufc::finite_element< %(classname)s >;
  using sub_element_types = std::tuple< %(create_sub_element)s >;

public:
  /// Constructor
  %(classname)s(%(constructor_arguments)s)
    : ufc::finite_element< %(classname)s >() %(initializer_list)s
  {
%(constructor)s
  }

  /// Destructor
  ~%(classname)s()
  {
%(destructor)s
  }

private:
  /// allow ufc_element_type to access private member functions
  friend ufc_element_type;

  /// Return a string identifying the finite element
  inline static constexpr const char * signature_impl()
  {
%(signature)s
  }

  /// Return the cell shape
  inline static constexpr ufc::shape cell_shape_impl()
  {
%(cell_shape)s
  }

  /// Return the topological dimension of the cell shape
  inline static constexpr unsigned int topological_dimension_impl()
  {
%(topological_dimension)s
  }

  /// Return the geometric dimension of the cell shape
  inline static constexpr unsigned int geometric_dimension_impl()
  {
%(geometric_dimension)s
  }

  /// Return the dimension of the finite element function space
  inline static constexpr unsigned int space_dimension_impl()
  {
%(space_dimension)s
  }

  /// Return the rank of the value space
  inline static constexpr unsigned int value_rank_impl()
  {
%(value_rank)s
  }

  /// Return the dimension of the value space for axis i
  inline static constexpr unsigned int value_dimension_impl( unsigned int i )
  {
%(value_dimension)s
  }

  /// Return the number of sub elements (for a mixed element)
  inline static constexpr unsigned int num_sub_elements_impl()
  {
%(num_sub_elements)s
  }

  /// Compute mapped coordinates for evaluate_basis()
  inline static void evaluate_basis_map_coordinates_impl( double &          X,
                                                          double &          Y,
                                                          double &          Z,
                                                          const double *    coordinates,
                                                          const ufc::cell & c)
  {
%(evaluate_basis_map_coordinates)s
  }

  /// Compute mapped coordinates for evaluate_basis()
  inline static void evaluate_basis_from_coordinates_impl( const double X,
                                                           const double Y,
                                                           const double Z,
                                                           double **    values )
  {
%(evaluate_basis_from_coordinates)s
  }

  /// Evaluate basis function i at given point in cell
  inline static void evaluate_basis_impl( unsigned int      i,
                                          double *          values,
                                          const double *    coordinates,
                                          const ufc::cell & c )
  {
%(evaluate_basis)s
  }

  /// Evaluate all basis functions at given point in cell
  inline static void evaluate_basis_all_impl( double *          values,
                                              const double *    coordinates,
                                              const ufc::cell & c )
  {
%(evaluate_basis_all)s
  }

  /// Evaluate order n derivatives of basis function i at given point in cell
  inline static void evaluate_basis_derivatives_impl( unsigned int      i,
                                                      unsigned int      n,
                                                      double *          values,
                                                      const double *    coordinates,
                                                      const ufc::cell & c )
  {
%(evaluate_basis_derivatives)s
  }

  /// Evaluate order n derivatives of all basis functions at given point in cell
  inline static void evaluate_basis_derivatives_all_impl( unsigned int      n,
                                                          double *          values,
                                                          const double *    coordinates,
                                                          const ufc::cell & c )
  {
%(evaluate_basis_derivatives_all)s
  }

  /// Evaluate linear functional for dof i on the function f
  template < typename function_type >
  inline static double evaluate_dof_impl( unsigned int                           i,
                                          const ufc::function< function_type > & f,
                                          const ufc::cell &                      c )
  {
%(evaluate_dof)s
  }

  /// Evaluate linear functionals for all dofs on the function f
  template < typename function_type >
  inline static void evaluate_dofs_impl( double *                               values,
                                         const ufc::function< function_type > & f,
                                         const ufc::cell &                      c )
  {
%(evaluate_dofs)s
  }

  /// Interpolate vertex values from dof values
  inline static void interpolate_vertex_values_impl( double *          vertex_values,
                                                     const double *    dof_values,
                                                     const ufc::cell & c )
  {
%(interpolate_vertex_values)s
  }

  /// Map coordinate xhat from reference cell to coordinate x in cell
  inline static void map_from_reference_cell_impl( double *          x,
                                                   const double *    xhat,
                                                   const ufc::cell & c )
  {
%(map_from_reference_cell)s
  }

  /// Map from coordinate x in cell to coordinate xhat in reference cell
  inline static void map_to_reference_cell_impl( double *          xhat,
                                                 const double *    x,
                                                 const ufc::cell & c )
  {
%(map_to_reference_cell)s
  }

  /// Create a new finite element for sub element i (for a mixed element)
  template < uint I >
  inline auto create_sub_element() const ->
    typename std::tuple_element< I, sub_element_types >::type *
  {
    using T = typename std::tuple_element< I, sub_element_types >::type;
    return new T;
  }

  /// Create a new class instance
  inline element_type * create() const
  {
    return new element_type;
  }
};
"""

finite_element_header = """\
/// This class defines the interface for a finite element.

class %(classname)s : public ufc::finite_element< %(classname)s >
{%(members)s
public:
  using element_type      = %(classname)s;
  using ufc_element_type  = ufc::finite_element< %(classname)s >;
  using sub_element_types = std::tuple< %(create_sub_element)s >;

public:
  /// Constructor
  %(classname)s(%(constructor_arguments)s)
    : ufc::finite_element< %(classname)s >%(initializer_list)s
  {
%(constructor)s
  }

  /// Destructor
  ~%(classname)s()
  {
%(destructor)s
  }

private:
  /// allow ufc_element_type to access private member functions
  friend ufc_element_type;

  /// Return a string identifying the finite element
  inline static constexpr const char * signature_impl()
  {
%(signature)s
  }

  /// Return the cell shape
  inline static constexpr ufc::shape cell_shape_impl()
  {
%(cell_shape)s
  }

  /// Return the topological dimension of the cell shape
  inline static constexpr unsigned int topological_dimension_impl()
  {
%(topological_dimension)s
  }

  /// Return the geometric dimension of the cell shape
  inline static constexpr unsigned int geometric_dimension_impl()
  {
%(geometric_dimension)s
  }

  /// Return the dimension of the finite element function space
  inline static constexpr unsigned int space_dimension_impl()
  {
%(space_dimension)s
  }

  /// Return the rank of the value space
  inline static constexpr unsigned int value_rank_impl()
  {
%(value_rank)s
  }

  /// Return the dimension of the value space for axis i
  inline static constexpr unsigned int value_dimension_impl( unsigned int i )
  {
%(value_dimension)s
  }

  /// Return the number of sub elements (for a mixed element)
  inline static constexpr unsigned int num_sub_elements_impl()
  {
%(num_sub_elements)s
  }

  /// Compute mapped coordinates for evaluate_basis()
  static void evaluate_basis_map_coordinates_impl( double &          X,
                                                   double &          Y,
                                                   double &          Z,
                                                   const double *    coordinates,
                                                   const ufc::cell & c);

  /// Compute mapped coordinates for evaluate_basis()
  static void evaluate_basis_from_coordinates_impl( const double X,
                                                    const double Y,
                                                    const double Z,
                                                    double **    values );

  /// Evaluate basis function i at given point in cell
  static void evaluate_basis_impl( unsigned int      i,
                                   double *          values,
                                   const double *    coordinates,
                                   const ufc::cell & c );

  /// Evaluate all basis functions at given point in cell
  static void evaluate_basis_all_impl( double *          values,
                                       const double *    coordinates,
                                       const ufc::cell & c );

  /// Evaluate order n derivatives of basis function i at given point in cell
  static void evaluate_basis_derivatives_impl( unsigned int      i,
                                               unsigned int      n,
                                               double *          values,
                                               const double *    coordinates,
                                               const ufc::cell & c );

  /// Evaluate order n derivatives of all basis functions at given point in cell
  static void evaluate_basis_derivatives_all_impl( unsigned int      n,
                                                   double *          values,
                                                   const double *    coordinates,
                                                   const ufc::cell & c );

  /// Evaluate linear functional for dof i on the function f
  template < typename function_type >
  inline static double evaluate_dof_impl( unsigned int                           i,
                                          const ufc::function< function_type > & f,
                                          const ufc::cell &                      c )
  {
%(evaluate_dof)s
  }

  /// Evaluate linear functionals for all dofs on the function f
  template < typename function_type >
  inline static void evaluate_dofs_impl( double *                               values,
                                         const ufc::function< function_type > & f,
                                         const ufc::cell &                      c )
  {
%(evaluate_dofs)s
  }

  /// Interpolate vertex values from dof values
  static void interpolate_vertex_values_impl( double *          vertex_values,
                                              const double *    dof_values,
                                              const ufc::cell & c );

  /// Map coordinate xhat from reference cell to coordinate x in cell
  static void map_from_reference_cell_impl( double *          x,
                                            const double *    xhat,
                                            const ufc::cell & c );

  /// Map from coordinate x in cell to coordinate xhat in reference cell
  static void map_to_reference_cell_impl( double *          xhat,
                                          const double *    x,
                                          const ufc::cell & c );

  /// Create a new finite element for sub element i (for a mixed element)
  template < uint I >
  inline auto create_sub_element() const ->
    typename std::tuple_element< I, sub_element_types >::type *
  {
    using T = typename std::tuple_element< I, sub_element_types >::type;
    return new T;
  }

  /// Create a new class instance
  inline element_type * create() const
  {
    return new element_type;
  }

};
"""

finite_element_implementation= """\
/// Compute mapped coordinates for evaluate_basis()
void %(classname)s::evaluate_basis_map_coordinates(double & X,
                                                   double & Y,
                                                   double & Z,
                                                   const double* coordinates,
                                                   const ufc::cell& c) const
{
%(evaluate_basis_map_coordinates)s
}

/// Compute mapped coordinates for evaluate_basis()
void %(classname)s::evaluate_basis_from_coordinates(const double X,
                                                    const double Y,
                                                    const double Z,
                                                    double** values) const
{
%(evaluate_basis_from_coordinates)s
}

/// Evaluate basis function i at given point in cell
void %(classname)s::evaluate_basis(unsigned int i,
                                   double* values,
                                   const double* coordinates,
                                   const ufc::cell& c) const
{
%(evaluate_basis)s
}

/// Evaluate all basis functions at given point in cell
void %(classname)s::evaluate_basis_all(double* values,
                                       const double* coordinates,
                                       const ufc::cell& c) const
{
%(evaluate_basis_all)s
}

/// Evaluate order n derivatives of basis function i at given point in cell
void %(classname)s::evaluate_basis_derivatives(unsigned int i,
                                               unsigned int n,
                                               double* values,
                                               const double* coordinates,
                                               const ufc::cell& c) const
{
%(evaluate_basis_derivatives)s
}

/// Evaluate order n derivatives of all basis functions at given point in cell
void %(classname)s::evaluate_basis_derivatives_all(unsigned int n,
                                                   double* values,
                                                   const double* coordinates,
                                                   const ufc::cell& c) const
{
%(evaluate_basis_derivatives_all)s
}

/// Interpolate vertex values from dof values
void %(classname)s::interpolate_vertex_values(double* vertex_values,
                                              const double* dof_values,
                                              const ufc::cell& c) const
{
%(interpolate_vertex_values)s
}

/// Map coordinate xhat from reference cell to coordinate x in cell
void %(classname)s::map_from_reference_cell(double* x,
                                            const double* xhat,
                                            const ufc::cell& c) const
{
%(map_from_reference_cell)s
}

/// Map from coordinate x in cell to coordinate xhat in reference cell
void %(classname)s::map_to_reference_cell(double* xhat,
                                          const double* x,
                                          const ufc::cell& c) const
{
%(map_to_reference_cell)s
}

"""
