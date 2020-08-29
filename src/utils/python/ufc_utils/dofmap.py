# Code generation format strings for UFC (Unified Form-assembly Code) v. 3.0.0.
# This code is released into the public domain.
#
# The FEniCS Project (http://www.fenicsproject.org/) 2006-2013.

dofmap_combined = """\
/// This class defines the interface for a local-to-global mapping of
/// degrees of freedom (dofs).

class %(classname)s : public ufc::dofmap< %(classname)s >
{%(members)s
public:
  using dofmap_type      = %(classname)s;
  using ufc_dofmap_type  = ufc::dofmap< %(classname)s >;
  using sub_dofmap_types = std::tuple<%(create_sub_dofmap)s>;

public:
  /// Constructor
  %(classname)s(%(constructor_arguments)s)
    : ufc::dofmap< %(classname)s >() %(initializer_list)s
  {
%(constructor)s
  }

  /// Destructor
  ~%(classname)s()
  {
%(destructor)s
  }

private:
  /// allow ufc_dofmap_type to access private member functions
  friend ufc_dofmap_type;

  /// Return a string identifying the dofmap
  inline static constexpr const char* signature_impl()
  {
%(signature)s
  }

  /// Return true iff mesh entities of topological dimension d are needed
  inline static constexpr bool needs_mesh_entities_impl(unsigned int d)
  {
%(needs_mesh_entities)s
  }

  /// Initialize dofmap for mesh (return true iff init_cell() is needed)
  inline bool init_mesh_impl( const ufc::mesh& m )
  {
%(init_mesh)s
  }

  /// Initialize dofmap for given cell
  inline static constexpr void init_cell_impl( const ufc::mesh& m,
                                               const ufc::cell& c )
  {
%(init_cell)s
  }

  /// Finish initialization of dofmap for cells
  inline static constexpr void init_cell_finalize_impl()
  {
%(init_cell_finalize)s
  }

  /// Return the topological dimension of the associated cell shape
  inline static constexpr unsigned int topological_dimension_impl()
  {
%(topological_dimension)s
  }

  /// Return the geometric dimension of the associated cell shape
  inline static constexpr unsigned int geometric_dimension_impl()
  {
%(geometric_dimension)s
  }

  /// Return the dimension of the global finite element function space
  inline unsigned int global_dimension_impl() const
  {
%(global_dimension)s
  }

  /// Return the dimension of the local finite element function space for a cell
  inline static constexpr unsigned int local_dimension_impl()
  {
%(local_dimension)s
  }

  /// Return the number of dofs on each cell facet
  inline static constexpr unsigned int num_facet_dofs_impl()
  {
%(num_facet_dofs)s
  }

  /// Return the number of sub dofmaps (for a mixed element)
  inline static constexpr unsigned int num_sub_dofmaps_impl()
  {
%(num_sub_dofmaps)s
  }

  /// Return the number of dofs associated with each cell entity of dimension d
  inline static constexpr unsigned int num_entity_dofs_impl( unsigned int d )
  {
%(num_entity_dofs)s
  }

  /// Tabulate the local-to-global mapping of dofs on a cell
  inline static constexpr void tabulate_dofs_impl( unsigned int *    dofs,
                                                   const ufc::mesh & m,
                                                   const ufc::cell & c )
  {
%(tabulate_dofs)s
  }

  /// Tabulate the local-to-local mapping from facet dofs to cell dofs
  inline static constexpr void tabulate_facet_dofs_impl( unsigned int * dofs,
                                                         unsigned int   facet )
  {
%(tabulate_facet_dofs)s
  }

  /// Tabulate the local-to-local mapping of dofs on entity (d, i)
  inline static constexpr void tabulate_entity_dofs_impl( unsigned int * dofs,
                                                          unsigned int   d,
                                                          unsigned int   i )
  {
%(tabulate_entity_dofs)s
  }

  /// Tabulate the coordinates of all dofs on a cell
  inline static constexpr void tabulate_coordinates_impl( double **         coordinates,
                                                          const ufc::cell & c )
  {
%(tabulate_coordinates)s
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

};
"""

dofmap_header = """\
/// This class defines the interface for a local-to-global mapping of
/// degrees of freedom (dofs).

class %(classname)s : public ufc::dofmap< %(classname)s >
{%(members)s
public:
  using dofmap_type      = %(classname)s;
  using ufc_dofmap_type  = ufc::dofmap< %(classname)s >;
  using sub_dofmap_types = std::tuple< %(create_sub_dofmap)s >;

public:
  /// Constructor
  %(classname)s(%(constructor_arguments)s)
    : ufc::dofmap< %(classname)s >() %(initializer_list)s
  {
%(constructor)s
  }

  /// Destructor
  ~%(classname)s()
  {
%(destructor)s
  }

private:
  /// allow ufc_dofmap_type to access private member functions
  friend ufc_dofmap_type;

  /// Return a string identifying the dofmap
  inline static constexpr const char* signature_impl()
  {
%(signature)s
  }

  /// Return true iff mesh entities of topological dimension d are needed
  inline static constexpr bool needs_mesh_entities_impl(unsigned int d)
  {
%(needs_mesh_entities)s
  }

  /// Initialize dofmap for mesh (return true iff init_cell() is needed)
  inline bool init_mesh_impl( const ufc::mesh& m )
  {
%(init_mesh)s
  }

  /// Initialize dofmap for given cell
  inline static constexpr void init_cell_impl( const ufc::mesh& m,
                                               const ufc::cell& c )
  {
%(init_cell)s
  }

  /// Finish initialization of dofmap for cells
  inline static constexpr void init_cell_finalize_impl()
  {
%(init_cell_finalize)s
  }

  /// Return the topological dimension of the associated cell shape
  inline static constexpr unsigned int topological_dimension_impl()
  {
%(topological_dimension)s
  }

  /// Return the geometric dimension of the associated cell shape
  inline static constexpr unsigned int geometric_dimension_impl()
  {
%(geometric_dimension)s
  }

  /// Return the dimension of the global finite element function space
  inline unsigned int global_dimension_impl() const
  {
%(global_dimension)s
  }

  /// Return the dimension of the local finite element function space for a cell
  inline static constexpr unsigned int local_dimension_impl()
  {
%(local_dimension)s
  }

  /// Return the number of dofs on each cell facet
  inline static constexpr unsigned int num_facet_dofs_impl()
  {
%(num_facet_dofs)s
  }

  /// Return the number of sub dofmaps (for a mixed element)
  inline static constexpr unsigned int num_sub_dofmaps_impl()
  {
%(num_sub_dofmaps)s
  }

  /// Return the number of dofs associated with each cell entity of dimension d
  inline static constexpr unsigned int num_entity_dofs_impl( unsigned int d )
  {
%(num_entity_dofs)s
  }

  /// Tabulate the local-to-global mapping of dofs on a cell
  inline static constexpr void tabulate_dofs_impl( unsigned int *    dofs,
                                                   const ufc::mesh & m,
                                                   const ufc::cell & c )
  {
%(tabulate_dofs)s
  }

  /// Tabulate the local-to-local mapping from facet dofs to cell dofs
  inline static constexpr void tabulate_facet_dofs_impl( unsigned int * dofs,
                                                         unsigned int   facet );

  /// Tabulate the local-to-local mapping of dofs on entity (d, i)
  inline static constexpr void tabulate_entity_dofs_impl( unsigned int * dofs,
                                                          unsigned int   d,
                                                          unsigned int   i );

  /// Tabulate the coordinates of all dofs on a cell
  inline static constexpr void tabulate_coordinates_impl( double **         coordinates,
                                                          const ufc::cell & c );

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

};
"""

dofmap_implementation = """\
/// Tabulate the local-to-local mapping from facet dofs to cell dofs
void %(classname)s::tabulate_facet_dofs(unsigned int* dofs,
                                        unsigned int facet) const
{
%(tabulate_facet_dofs)s
}

/// Tabulate the local-to-local mapping of dofs on entity (d, i)
void %(classname)s::tabulate_entity_dofs(unsigned int* dofs,
                                  unsigned int d, unsigned int i) const
{
%(tabulate_entity_dofs)s
}

/// Tabulate the coordinates of all dofs on a cell
void %(classname)s::tabulate_coordinates(double** coordinates,
                                         const ufc::cell& c) const
{
%(tabulate_coordinates)s
}

"""
