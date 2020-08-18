// This is UFC (Unified Form-assembly Code) v. 2.2.0.
// This code is released into the public domain.
//
// The FEniCS Project (http://www.fenicsproject.org/) 2006-2013.

#ifndef __UFC_H
#define __UFC_H

#define UFC_VERSION_MAJOR 3
#define UFC_VERSION_MINOR 0
#define UFC_VERSION_MAINTENANCE 0

const char UFC_VERSION[] = "3.0.0";

#include <iostream>

namespace ufc
{

//-----------------------------------------------------------------------------

namespace traits
{

template < typename T, typename... >
struct join_tuples
{
  using type = T;
};

template < typename... Ts1, typename... Ts2, typename... Ts3 >
struct join_tuples< std::tuple< Ts1... >, std::tuple< Ts2... >, Ts3... >
  : public join_tuples< std::tuple< Ts1..., Ts2... >, Ts3... >
{
};

} // namespace traits

//-----------------------------------------------------------------------------

/// Valid cell shapes
enum shape
{
  interval,
  triangle,
  quadrilateral,
  tetrahedron,
  hexahedron
};

//-----------------------------------------------------------------------------

/// This class defines the data structure for a finite element mesh.

class mesh
{
public:
  /// Constructor
  mesh()
    : topological_dimension( 0 )
    , geometric_dimension( 0 )
    , num_entities( 0 )
  {
  }

  /// Destructor
  virtual ~mesh()
  {
  }

  /// Topological dimension of the mesh
  unsigned int topological_dimension;

  /// Geometric dimension of the mesh
  unsigned int geometric_dimension;

  /// Array of the global number of entities of each topological dimension
  unsigned int * num_entities;
};

//-----------------------------------------------------------------------------

/// This class defines the data structure for a cell in a mesh.

class cell
{
public:
  /// Constructor
  cell()
    : cell_shape( interval )
    , topological_dimension( 0 )
    , geometric_dimension( 0 )
    , entity_indices( 0 )
    , coordinates( 0 )
    , index( 0 )
    , local_facet( -1 )
    , mesh_identifier( -1 )
  {
  }

  /// Destructor
  virtual ~cell()
  {
  }

  /// Shape of the cell
  shape cell_shape;

  /// Topological dimension of the mesh
  unsigned int topological_dimension;

  /// Geometric dimension of the mesh
  unsigned int geometric_dimension;

  /// Array of global indices for the mesh entities of the cell
  unsigned int ** entity_indices;

  /// Array of coordinates for the vertices of the cell
  double ** coordinates;

  /// Cell index (short-cut for entity_indices[topological_dimension][0])
  unsigned int index;

  /// Local facet index
  int local_facet;

  /// Unique mesh identifier
  int mesh_identifier;
};

//-----------------------------------------------------------------------------

/// This class defines the interface for a general tensor-valued function.

template < typename Function_t >
class function
{
public:
  /// Evaluate function at given point in cell
  inline void evaluate( double *       values,
                        const double * coordinates,
                        const cell &   c ) const
  {
    Function_t const & func = static_cast< Function_t const & >( *this );
    func.evaluate_impl();
  }

private:
  // force Base class to be inherited
  function() = default;

  // allow child class to access the Base classes interface functions
  friend Function_t;
};

//-----------------------------------------------------------------------------

/// This class defines the interface for a finite element.
template < typename Element_t >
class finite_element
{
public:
  using element_type = Element_t;

  // this type is a tuple containing all types of sub elements
  // if there are no sub elements the tuple is empty
  using sub_element_types = typename element_type::sub_element_types;
  // using sub_element_types =
  //   typename join_tuples< element_type::sub_element_types >::type

public:
  /// Return a string identifying the finite element
  inline static constexpr const char * signature()
  {
    return element_type::signature_impl();
  }

  /// Return the cell shape
  inline static constexpr shape cell_shape()
  {
    return element_type::cell_shape_impl();
  }

  /// Return the topological dimension of the cell shape
  inline static constexpr unsigned int topological_dimension()
  {
    return element_type::topological_dimension_impl();
  }

  /// Return the geometric dimension of the cell shape
  inline static constexpr unsigned int geometric_dimension()
  {
    return element_type::geometric_dimension_impl();
  }

  /// Return the dimension of the finite element function space
  inline static constexpr unsigned int space_dimension()
  {
    return element_type::space_dimension_impl();
  }

  /// Return the rank of the value space
  inline static constexpr unsigned int value_rank()
  {
    return element_type::value_rank_impl();
  }

  /// Return the dimension of the value space for axis i
  inline static constexpr unsigned int value_dimension( unsigned int i )
  {
    return element_type::value_dimension_impl();
  }

  /// Compute mapped coordinates for evaluate_basis_from_coordinates()
  inline void evaluate_basis_map_coordinates( double &          X,
                                              double &          Y,
                                              double &          Z,
                                              const double *    coordinates,
                                              const ufc::cell & c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.evaluate_basis_map_coordinates_impl(
      X, Y, Z, coordinates, c );
  }

  /// Evaluate all basis functions at a given coordinate
  inline void evaluate_basis_from_coordinates( const double X,
                                               const double Y,
                                               const double Z,
                                               double **    values ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.evaluate_basis_from_coordinates_impl( X, Y, Z, values );
  }

  /// Evaluate basis function i at given point in cell
  inline void evaluate_basis( unsigned int   i,
                              double *       values,
                              const double * coordinates,
                              const cell &   c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.evaluate_basis_impl( i, values, coordinates, c );
  }

  /// Evaluate all basis functions at given point in cell
  inline void evaluate_basis_all( double *       values,
                                  const double * coordinates,
                                  const cell &   c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.evaluate_basis_all_impl( values, coordinates, c );
  }

  /// Evaluate order n derivatives of basis function i at given point in cell
  inline void evaluate_basis_derivatives( unsigned int   i,
                                          unsigned int   n,
                                          double *       values,
                                          const double * coordinates,
                                          const cell &   c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.evaluate_basis_derivatives_impl(
      i, n, values, coordinates, c );
  }

  /// Evaluate order n derivatives of all basis functions at given point in cell
  inline void evaluate_basis_derivatives_all( unsigned int   n,
                                              double *       values,
                                              const double * coordinates,
                                              const cell &   c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.evaluate_basis_derivatives_all_impl(
      n, values, coordinates, c );
  }

  /// Evaluate linear functional for dof i on the function f
  template < typename Function_t >
  inline double evaluate_dof( unsigned int                   i,
                              const function< Function_t > & f,
                              const cell &                   c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.evaluate_dof_impl( i, f, c );
  }

  /// Evaluate linear functionals for all dofs on the function f
  template < typename Function_t >
  inline void evaluate_dofs( double *                       values,
                             const function< Function_t > & f,
                             const cell &                   c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.evaluate_dofs_impl( values, f, c );
  }

  /// Interpolate vertex values from dof values
  inline void interpolate_vertex_values( double *       vertex_values,
                                         const double * dof_values,
                                         const cell &   c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.interpolate_vertex_values_impl(
      vertex_values, dof_values, c );
  }

  /// Map coordinate xhat from reference cell to coordinate x in cell
  inline void map_from_reference_cell( double *       x,
                                       const double * xhat,
                                       const cell &   c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.map_from_reference_cell_impl( x, xhat, c );
  }

  /// Map from coordinate x in cell to coordinate xhat in reference cell
  inline void map_to_reference_cell( double *       xhat,
                                     const double * x,
                                     const cell &   c ) const
  {
    element_type const & element = static_cast< element_type const & >( *this );
    return element.map_to_reference_cell_impl( xhat, x, c );
  }

  /// Return the number of sub elements (for a mixed element)
  inline static constexpr unsigned int num_sub_elements()
  {
    return element_type::num_sub_elements();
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

private:
  // force Base class to be inherited
  finite_element() = default;

  // allow child class to access the Base classes interface functions
  friend element_type;
};

//-----------------------------------------------------------------------------

/// This class defines the interface for a local-to-global mapping of
/// degrees of freedom (dofs).

template < typename DofMap_t >
class dofmap
{
public:
  using dofmap_type = DofMap_t;

  // this type is a tuple containing all types of sub dofmaps
  // if there are no sub dofmaps the tuple is empty
  using sub_dofmap_types = typename dofmap_type::sub_dofmap_types;
  // using sub_dofmap_types =
  //   typename join_tuples< dofmap_type::sub_dofmap_types >::type
public:
  /// Return a string identifying the dofmap
  inline static constexpr const char * signature()
  {
    return dofmap_type::signature_impl();
  }

  /// Return true iff mesh entities of topological dimension d are needed
  inline static constexpr bool needs_mesh_entities( unsigned int d )
  {
    return dofmap_type::needs_mesh_entities_impl( d );
  }

  /// Initialize dofmap for mesh (return true iff init_cell() is needed)
  inline static constexpr bool init_mesh( const mesh & mesh )
  {
    return dofmap_type::init_mesh_impl( mesh );
  }

  /// Initialize dofmap for given cell
  inline static constexpr void init_cell( const mesh & m, const cell & c )
  {
    return dofmap_type::init_cell_impl( m, c );
  }

  /// Finish initialization of dofmap for cells
  inline static constexpr void init_cell_finalize()
  {
    return dofmap_type::init_cell_finalize_impl();
  }

  /// Return the topological dimension of the associated cell shape
  inline static constexpr unsigned int topological_dimension()
  {
    return dofmap_type::topological_dimension_impl();
  }

  /// Return the geometric dimension of the associated cell shape
  inline static constexpr unsigned int geometric_dimension()
  {
    return dofmap_type::geometric_dimension_impl();
  }

  /// Return the dimension of the global finite element function space
  inline static constexpr unsigned int global_dimension()
  {
    return dofmap_type::global_dimension_impl();
  }

  inline static constexpr unsigned int local_dimension()
  {
    return dofmap_type::local_dimension_impl();
  }

  /// Return the number of dofs on each cell facet
  inline static constexpr unsigned int num_facet_dofs()
  {
    return dofmap_type::num_facet_dofs_impl();
  }

  /// Return the number of dofs associated with each cell entity of dimension d
  inline static constexpr unsigned int num_entity_dofs( unsigned int d )
  {
    return dofmap_type::num_entity_dofs_impl( d );
  }

  /// Tabulate the local-to-global mapping of dofs on a cell
  inline static constexpr void
    tabulate_dofs( unsigned int * dofs, const mesh & m, const cell & c )
  {
    return dofmap_type::tabulate_dofs_impl( dofs, m, c );
  }

  /// Tabulate the local-to-local mapping from facet dofs to cell dofs
  inline static constexpr void tabulate_facet_dofs( unsigned int * dofs,
                                                    unsigned int   facet )
  {
    return dofmap_type::tabulate_facet_dofs_impl( dofs, facet );
  }

  /// Tabulate the local-to-local mapping of dofs on entity (d, i)
  inline static constexpr void
    tabulate_entity_dofs( unsigned int * dofs, unsigned int d, unsigned int i )
  {
    return dofmap_type::tabulate_entity_dofs_impl( dofs, d, i );
  }

  /// Tabulate the coordinates of all dofs on a cell
  inline static constexpr void tabulate_coordinates( double **    coordinates,
                                                     const cell & c )
  {
    return dofmap_type::tabulate_coordinates_impl( coordinates, c );
  }

  /// Return the number of sub dofmaps (for a mixed element)
  inline static constexpr unsigned int num_sub_dofmaps()
  {
    return dofmap_type::num_sub_dofmaps_impl();
  }

  /// Create a new finite element for sub element i (for a mixed element)
  template < uint I >
  inline auto create_sub_dofmap() const ->
    typename std::tuple_element< I, sub_dofmap_types >::type *
  {
    using T = typename std::tuple_element< I, sub_dofmap_types >::type;
    return new T;
  }

  /// Create a new class instance
  inline dofmap_type * create() const
  {
    return new dofmap_type;
  }

private:
  // force Base class to be inherited
  dofmap() = default;

  // allow child class to access the Base classes interface functions
  friend dofmap_type;
};

//-----------------------------------------------------------------------------

/// This class defines the interface for the tabulation of the cell
/// tensor corresponding to the local contribution to a form from
/// the integral over a cell.

class cell_integral
{
public:
  /// Constructor
  cell_integral()
  {
  }

  /// Destructor
  virtual ~cell_integral()
  {
  }

  /// Tabulate the tensor for the contribution from a local cell
  virtual void tabulate_tensor( double *               A,
                                const double * const * w,
                                const cell &           c ) const = 0;
};

//-----------------------------------------------------------------------------

/// This class defines the interface for the tabulation of the
/// exterior facet tensor corresponding to the local contribution to
/// a form from the integral over an exterior facet.

class exterior_facet_integral
{
public:
  /// Constructor
  exterior_facet_integral()
  {
  }

  /// Destructor
  virtual ~exterior_facet_integral()
  {
  }

  /// Tabulate the tensor for the contribution from a local exterior facet
  virtual void tabulate_tensor( double *               A,
                                const double * const * w,
                                const cell &           c,
                                unsigned int           facet ) const = 0;
};

//-----------------------------------------------------------------------------

/// This class defines the interface for the tabulation of the
/// interior facet tensor corresponding to the local contribution to
/// a form from the integral over an interior facet.

class interior_facet_integral
{
public:
  /// Constructor
  interior_facet_integral()
  {
  }

  /// Destructor
  virtual ~interior_facet_integral()
  {
  }

  /// Tabulate the tensor for the contribution from a local interior facet
  virtual void tabulate_tensor( double *               A,
                                const double * const * w,
                                const cell &           c0,
                                const cell &           c1,
                                unsigned int           facet0,
                                unsigned int           facet1 ) const = 0;
};

//-----------------------------------------------------------------------------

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

template < typename Form_t >
class form
{
public:
  using finite_element_types = typename Form_t::finite_element_types;
  using dofmap_types         = typename Form_t::dofmap_types;
  using cell_integral_types  = typename Form_t::cell_integral_types;
  using exterior_facet_integral_types =
    typename Form_t::exterior_facet_integral_types;
  using interior_facet_integral_types =
    typename Form_t::interior_facet_integral_types;

public:
  /// Return a string identifying the form
  inline static constexpr const char * signature()
  {
    return Form_t::signature_impl();
  }

  /// Return the rank of the global tensor (r)
  inline static constexpr unsigned int rank()
  {
    return Form_t::rank_impl();
  }

  /// Return the number of coefficients (n)
  inline static constexpr unsigned int num_coefficients()
  {
    return Form_t::num_coefficients_impl();
  }

  /// Return the number of cell integrals
  inline static constexpr unsigned int num_cell_integrals()
  {
    return Form_t::num_cell_integrals_impl();
  }

  /// Return the number of exterior facet integrals
  inline static constexpr unsigned int num_exterior_facet_integrals()
  {
    return Form_t::num_exterior_facet_integrals_impl();
  }

  /// Return the number of interior facet integrals
  inline static constexpr unsigned int num_interior_facet_integrals()
  {
    return Form_t::num_interior_facet_integrals_impl();
  }

  /// Create a new finite element for argument function i
  template < unsigned int I >
  inline auto create_finite_element() const ->
    typename std::tuple_element< I, finite_element_types >::type *
  {
    using T = typename std::tuple_element< I, finite_element_types >::type;
    return new T;
  }

  /// Create a new dofmap for argument function i
  template < unsigned int I >
  inline auto create_dofmap() const ->
    typename std::tuple_element< I, dofmap_types >::type *
  {
    using T = typename std::tuple_element< I, dofmap_types >::type;
    return new T;
  }

  /// Create a new cell integral on sub domain i
  template < unsigned int I >
  inline auto create_cell_integral() const ->
    typename std::tuple_element< I, cell_integral_types >::type *
  {
    using T = typename std::tuple_element< I, cell_integral_types >::type;
    return new T;
  }

  /// Create a new exterior facet integral on sub domain i
  template < unsigned int I >
  inline auto create_exterior_facet_integral() const ->
    typename std::tuple_element< I, exterior_facet_integral_types >::type *
  {
    using T =
      typename std::tuple_element< I, exterior_facet_integral_types >::type;
    return new T;
  }

  /// Create a new interior facet integral on sub domain i
  template < unsigned int I >
  inline auto create_interior_facet_integral() const ->
    typename std::tuple_element< I, interior_facet_integral >::type *
  {
    using T = typename std::tuple_element< I, interior_facet_integral >::type;
    return new T;
  }

private:
  // force Base class to be inherited
  form() = default;

  // allow child class to access the Base classes interface functions
  friend Form_t;
};

//-----------------------------------------------------------------------------

} // namespace ufc

#endif
